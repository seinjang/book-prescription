"""약봉투(want, 읽을 책)와 서재(done, 다 읽은 책). 쿠키로 주인을 알아본다. 카카오로 로그인하면 다른 기기에서도 같은 쿠키를 받는다."""

from __future__ import annotations

import logging
import os
import secrets
from collections import Counter
from typing import Annotated, Literal

import psycopg
from fastapi import APIRouter, Depends, HTTPException, Query, Request
from fastapi.responses import JSONResponse, Response
from pydantic import BaseModel, Field, StringConstraints

from . import login, rx, session
from .symptoms import SHELF, SYMPTOMS
from .templating import templates

log = logging.getLogger("mybooks")
router = APIRouter(dependencies=[Depends(rx.must_be_open)])

MOST = 500  # 한 사람이 꽂을 수 있는 책 수
BEGINNER = 5  # 다 읽은 책이 이보다 적으면 칭호를 정하지 않는다
CABINET = {book.isbn: (book.title, book.author, s.group) for s in SYMPTOMS for book in SHELF[s.slug]}
# 가장 많이 읽은 처방, 그다음 처방. 한 처방만 읽었으면 두 번째가 비어 있다
TITLES = {
    ("warmth", ""): "이불 속 이야기꾼", ("warmth", "wisdom"): "다정한 사색가",
    ("warmth", "adventure"): "포근한 방랑자", ("warmth", "courage"): "상냥한 도전자",
    ("wisdom", ""): "밤샘 연구가", ("wisdom", "warmth"): "따뜻한 탐구자",
    ("wisdom", "adventure"): "별 보는 철학자", ("wisdom", "courage"): "행동하는 현자",
    ("adventure", ""): "지도 밖 탐험가", ("adventure", "warmth"): "낭만 여행자",
    ("adventure", "wisdom"): "호기심 많은 지도 제작자", ("adventure", "courage"): "겁 없는 개척자",
    ("courage", ""): "맨손의 용사", ("courage", "warmth"): "마음 여린 용사",
    ("courage", "wisdom"): "작전 짜는 기사", ("courage", "adventure"): "일단 떠나는 모험가",
}  # fmt: skip


def reader_title(groups: list[str]) -> str:
    """다 읽은 책의 처방을 최근에 읽은 순서로 받는다. 권수가 같으면 최근에 읽은 처방이 앞선다."""
    if len(groups) < BEGINNER:
        return "견습 서재지기"
    ranks = [group for group, _ in Counter(groups).most_common(2)]  # 권수가 같으면 먼저 나온 것이 앞에 온다
    return TITLES[(ranks[0], ranks[1] if len(ranks) > 1 else "")]


class Change(BaseModel):
    state: Literal["want", "done"] = "want"
    stars: Annotated[int, Field(ge=0, le=5)] = 0
    note: Annotated[str, StringConstraints(strip_whitespace=True, max_length=100)] = ""


def find_book(db: psycopg.Connection, isbn: str) -> tuple:
    found = CABINET.get(isbn) or db.execute('select title, author, "group" from books where isbn13 = %s', (isbn,)).fetchone()
    if not found:
        raise HTTPException(404)
    return found


def load(db: psycopg.Connection, owner: str) -> dict:
    rows = db.execute(
        """select isbn13, title, author, "group", state, stars, note from my_books where owner_hash = %s
        order by coalesce(done_at, added_at) desc""",
        (owner,),
    ).fetchall()
    keys = ("isbn", "title", "author", "group", "state", "stars", "note")
    books = [dict(zip(keys, row), cover=rx.COVERS.get(row[0], f"blank-{row[3]}")) for row in rows]  # noqa: B905
    done = [book for book in books if book["state"] == "done"]
    return {
        "want": [book for book in books if book["state"] == "want"], "done": done,
        "title": reader_title([book["group"] for book in done]), "left": BEGINNER - len(done),
    }  # fmt: skip


@router.get("/v1/my")
def read(request: Request, response: Response) -> dict:
    """앱이 읽는 서재. 지난 처방전도 다시 열 수 있게 함께 준다."""
    owner = rx.owner_hash(request)
    with rx.connect() as db:
        shelf = load(db, owner)
        rows = db.execute(
            """select id, symptom, "group", to_char(created_at at time zone interval '9 hours', 'FMMM"월" FMDD"일"')
            from prescriptions where owner_hash = %s order by created_at desc limit 20""",
            (owner,),
        ).fetchall()
    response.headers["Cache-Control"] = "private, no-store"
    past = [dict(zip(("id", "symptom", "group", "day"), row)) for row in rows]  # noqa: B905
    return {**shelf, "login": login.is_open(), "linked": login.is_linked(request), "prescriptions": past}


@router.get("/my")
def my(request: Request, came: Annotated[str, Query(alias="login")] = ""):
    with rx.connect() as db:
        shelf = load(db, rx.owner_hash(request))
    context = {
        **shelf,
        "login": login.is_open(), "linked": login.is_linked(request), "came": came,
        "moving": not os.environ.get("BP_ORIGIN"),
    }  # fmt: skip
    page = templates.TemplateResponse(request, "my.html", context)
    page.headers["Cache-Control"] = "private, no-store"
    page.headers["X-Robots-Tag"] = "noindex"
    return page


@router.put("/v1/my/{isbn}")
def keep(request: Request, isbn: str, change: Change):
    token = session.read(request).owner or secrets.token_urlsafe(32)
    owner = rx.hashed(token)
    with rx.connect() as db:
        title, author, group = find_book(db, isbn)
        saved = db.execute(
            """insert into my_books (owner_hash, isbn13, title, author, "group", state, stars, note, done_at)
            select %(owner)s::text, %(isbn)s::varchar, %(title)s, %(author)s, %(group)s, %(state)s::varchar, %(stars)s::smallint, %(note)s,
                case when %(state)s::varchar = 'done' then now() end
            where (select count(*) from my_books where owner_hash = %(owner)s::text) < %(most)s
                or exists (select 1 from my_books where owner_hash = %(owner)s::text and isbn13 = %(isbn)s::varchar)
            on conflict (owner_hash, isbn13) do update set state = excluded.state, stars = excluded.stars, note = excluded.note,
                done_at = case when excluded.state = 'done' then coalesce(my_books.done_at, now()) end""",
            {"owner": owner, "isbn": isbn, "title": title, "author": author, "group": group, "most": MOST, **change.model_dump()},
        )
    if not saved.rowcount:
        return JSONResponse({"status": "full"}, 409)
    log.info("my %s", change.state)
    response = JSONResponse({"status": "ready"})
    rx.remember(response, request, token)
    return response


@router.post("/v1/my/{isbn}", status_code=200)
def add(request: Request, isbn: str):
    """처방전에서 꽂을 때 쓴다. 이미 있는 책이면 읽은 기록을 건드리지 않는다."""
    with rx.connect() as db:
        if db.execute("select 1 from my_books where owner_hash = %s and isbn13 = %s", (rx.owner_hash(request), isbn)).fetchone():
            return {"status": "ready"}
    return keep(request, isbn, Change())


@router.delete("/v1/my/{isbn}", status_code=204)
def drop(request: Request, isbn: str) -> Response:
    with rx.connect() as db:
        db.execute("delete from my_books where owner_hash = %s and isbn13 = %s", (rx.owner_hash(request), isbn))
    return Response(status_code=204)


@router.delete("/v1/me", status_code=204)
def forget(request: Request) -> Response:
    """남긴 처방전과 서재를 모두 지운다. 로그인했으면 화면이 카카오로 한 번 더 가서 연결도 끊는다."""
    owner = rx.owner_hash(request)
    with rx.connect() as db, db.transaction():
        db.execute("delete from my_books where owner_hash = %s", (owner,))
        db.execute("delete from prescriptions where owner_hash = %s", (owner,))
    log.info("forget")
    response = Response(status_code=204)
    session.write(response, request, session.Session(leaving=login.is_linked(request)))
    return response
