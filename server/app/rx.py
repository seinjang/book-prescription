"""고민을 쓰고 받는 처방전과 도서관 찾기."""

from __future__ import annotations

import hashlib
import logging
import os
import re
import secrets
from typing import Annotated, Literal
from uuid import UUID

import httpx
import psycopg
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import JSONResponse, Response
from pydantic import BaseModel, StringConstraints

from . import engine, libraries, limits, llm, session
from .crisis import has_risk_phrase
from .symptoms import GROUPS, SHELF
from .templating import templates

log = logging.getLogger("rx")
POTIONS = {"warmth": "blanket-kick", "wisdom": "feed-overdose", "adventure": "same-day", "courage": "quit-urge"}


def is_open() -> bool:
    """AI 키와 DB가 준비된 서버에서만 연다."""
    return all(os.environ.get(name) for name in ("BP_GEMINI_PAID_KEY", "DATABASE_URL"))


def must_be_open() -> None:
    if not is_open():
        raise HTTPException(404)


router = APIRouter(dependencies=[Depends(must_be_open)])


def connect() -> psycopg.Connection:
    # shortcut: 요청마다 새로 연결해 0.5초쯤 더 걸린다. 방문이 늘면 연결 풀로 바꾼다
    url = os.environ["DATABASE_URL"].strip(" \r\n'\"")  # 배포 화면에 따옴표까지 붙여 넣어도 열리게 한다
    return psycopg.connect(url, autocommit=True, connect_timeout=10, prepare_threshold=None)


def hashed(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def owner_hash(request: Request) -> str:
    return hashed(session.read(request).owner)


def remember(response: Response, request: Request, token: str) -> None:
    session.write(response, request, session.read(request)._replace(owner=token))


# 오래된 기록은 새 처방이 나갈 때 함께 지운다. 안내 화면(about.html)에 적은 기간과 같아야 한다
CLEAN = """
delete from prescriptions where created_at < now() - interval '1 year';
delete from visits_daily where day < current_date - 30;
delete from requests where created_at < now() - interval '1 day';
"""


def failed(error: Exception) -> JSONResponse:
    log.warning("failed %s", error if isinstance(error, (llm.LLMError, libraries.LibraryError)) else type(error).__name__)
    return JSONResponse({"status": "error"}, 503)


class Worry(BaseModel):
    text: Annotated[str, StringConstraints(strip_whitespace=True, min_length=10, max_length=500)]
    answer: Literal["", "warmth", "wisdom", "adventure", "courage", "skip"] = ""
    request_id: UUID
    adult: bool = False  # 만 18세 이상이라고 답했는지. 저장하지 않는다


class Replace(BaseModel):
    reason: Literal["read", "heavy", "light", "other"]


@router.get("/worry")
def worry(request: Request):
    return templates.TemplateResponse(request, "worry.html", {})


@router.get("/help")
def help_page(request: Request):
    return templates.TemplateResponse(request, "help.html", {})


@router.post("/v1/prescriptions")
def create(request: Request, worry: Worry):
    if has_risk_phrase(worry.text):  # DB가 멈춰도 안내는 나가야 한다
        log.info("rx crisis")
        return {"status": "crisis"}
    if not worry.adult:  # Gemini API 약관: 18세 미만이 쓰는 서비스에 넣을 수 없다. 위기 확인보다 먼저 막지 않는다
        log.info("rx age")
        return {"status": "age"}
    token = session.read(request).owner or secrets.token_urlsafe(32)
    owner = hashed(token)
    try:
        with connect() as db, httpx.Client() as client:
            try:
                result = engine.prescribe(db, client, worry.text, worry.answer, owner, worry.request_id)
            except llm.LLMError:
                limits.return_visit(db, owner)
                raise
            if isinstance(result, engine.Prescribed):
                group = db.execute('select "group" from prescriptions where id = %s', (result.id,)).fetchone()[0]
                db.execute(CLEAN)
    except (llm.LLMError, psycopg.Error) as error:
        return failed(error)
    status = {engine.Crisis: "crisis", engine.AskBack: "ask", engine.LimitReached: "limit", engine.Busy: "busy"}.get(type(result), "ready")
    log.info("rx %s", status)
    if status != "ready":
        return {"status": status}
    potion = f"/static/img/potion-{POTIONS[group]}.png"
    response = JSONResponse({"status": "ready", "url": f"/p/{result.id}", "liquid": GROUPS[group].liquid, "potion": potion})
    remember(response, request, token)
    return response


def load(request: Request, id: UUID) -> dict:
    with connect() as db:
        rx = db.execute(
            'select "group", symptom, summary, owner_hash = %s, shared_at is not null, cardinality(seen) from prescriptions where id = %s',
            (owner_hash(request), id),
        ).fetchone()
        if not rx or not (rx[3] or rx[4]):
            raise HTTPException(404)
        items = db.execute(
            """select i.id, i."group", i.reason, i.dose, i.side, b.isbn13, b.title, b.author
            from prescription_items i join books b on b.id = i.book_id where prescription_id = %s order by i.id""",
            (id,),
        ).fetchall()
    keys = ("id", "group", "reason", "dose", "side", "isbn", "title", "author")
    return {
        "id": id, "group": rx[0], "symptom": rx[1], "summary": rx[2], "mine": rx[3], "shared": rx[4],
        "left": engine.REPLACES - rx[5], "potion": POTIONS[rx[0]],
        "items": [dict(zip(keys, item), cover=COVERS.get(item[5], f"blank-{item[1]}")) for item in items],  # noqa: B905
    }  # fmt: skip


@router.get("/v1/prescriptions/{id}")
def read(request: Request, response: Response, id: UUID) -> dict:
    """앱이 읽는 처방전. 요약과 추천 이유가 들어 있어 만든 사람에게만 준다."""
    rx = load(request, id)
    if not rx["mine"]:
        raise HTTPException(404)
    response.headers["Cache-Control"] = "private, no-store"
    return rx


@router.get("/p/{id}")
def show(request: Request, id: UUID):
    rx = load(request, id)
    log.info("rx view %s", "mine" if rx["mine"] else "share")
    page = templates.TemplateResponse(request, "rx.html", {**rx, "g": GROUPS[rx["group"]], "regions": libraries.REGIONS})
    page.headers["X-Robots-Tag"] = "noindex"
    page.headers["Cache-Control"] = "private, no-store"
    return page


@router.api_route("/v1/prescriptions/{id}/share", methods=["POST", "DELETE"], status_code=204)
def share(request: Request, id: UUID) -> Response:
    value = "now()" if request.method == "POST" else "null"
    with connect() as db:
        changed = db.execute(f"update prescriptions set shared_at = {value} where id = %s and owner_hash = %s", (id, owner_hash(request)))
        if not changed.rowcount:
            raise HTTPException(404)
    log.info("rx share %s", request.method)
    return Response(status_code=204)


@router.post("/v1/items/{id}/replace")
def replace(request: Request, id: int, body: Replace):
    try:
        with connect() as db, httpx.Client() as client:
            done = engine.replace_item(db, client, id, body.reason, owner_hash(request))
    except (llm.LLMError, psycopg.Error) as error:
        return failed(error)
    if done is None:
        raise HTTPException(404)
    return {"status": "ready" if done else "limit"}


ON_SHELF = {book.isbn for books in SHELF.values() for book in books}
COVERS = {book.isbn: book.cover for books in SHELF.values() for book in books}


def must_be_ours(db: psycopg.Connection, isbn: str) -> str:
    """우리가 권한 책만 찾아 준다. 아무 책이나 물어보면 정보나루 한도가 금방 찬다."""
    if isbn not in ON_SHELF and not db.execute("select 1 from books where isbn13 = %s", (isbn,)).fetchone():
        raise HTTPException(404)
    return isbn


def in_library(look):
    """정보나루가 막혀도 처방전은 그대로 쓸 수 있게 이 영역만 실패로 답한다."""
    try:
        with connect() as db, httpx.Client() as client:
            return look(db, client)
    except (libraries.LibraryError, psycopg.Error) as error:
        return failed(error)


@router.get("/v1/places")
def places():
    return in_library(libraries.places)


@router.get("/v1/books/{isbn}/libraries")
def book_libraries(isbn: str, region: str):
    if region not in libraries.REGIONS:
        raise HTTPException(404)
    return in_library(lambda db, client: libraries.holders(db, client, must_be_ours(db, isbn), region))


@router.get("/v1/books/{isbn}/libraries/{library}/loan")
def loan(isbn: str, library: str):
    if not re.fullmatch(r"\d{4,8}", library):
        raise HTTPException(404)
    return in_library(lambda db, client: {"available": libraries.available(db, client, must_be_ours(db, isbn), library)})
