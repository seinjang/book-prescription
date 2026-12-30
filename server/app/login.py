"""카카오 로그인. 서재를 다른 기기에서도 열 수 있게 묶는다. 이름과 이메일은 받지 않고 회원번호도 저장하지 않는다."""

from __future__ import annotations

import hashlib
import hmac
import logging
import os
import secrets
import time
from urllib.parse import urlencode

import httpx
import psycopg
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import JSONResponse, RedirectResponse, Response
from pydantic import BaseModel

from . import rx, session

log = logging.getLogger("login")
AUTH = "https://kauth.kakao.com/oauth"
API = "https://kapi.kakao.com/v1/user"
MARK = "k."  # 로그인한 쿠키는 이 글자로 시작한다
APP = "bookrx://login"  # 앱으로 돌아가는 주소. 다른 주소로는 절대 보내지 않는다
TICKET_SECONDS = 120


def is_open() -> bool:
    return rx.is_open() and all(os.environ.get(name) for name in ("BP_KAKAO_KEY", "BP_KAKAO_SECRET", "BP_LOGIN_SECRET"))


def must_be_open() -> None:
    if not is_open():
        raise HTTPException(404)


router = APIRouter(dependencies=[Depends(must_be_open)])


def is_linked(request: Request) -> bool:
    return session.read(request).owner.startswith(MARK)


def token_for(kakao_id: int) -> str:
    """같은 사람이면 어느 기기에서든 같은 쿠키가 나온다. BP_LOGIN_SECRET이 바뀌면 모두 서재를 잃는다."""
    # shortcut: 기기마다 쿠키가 같아 한 기기만 골라 내보낼 수 없다. 그 기능이 필요하면 로그인 테이블을 만든다
    return MARK + hmac.new(os.environ["BP_LOGIN_SECRET"].encode(), str(kakao_id).encode(), hashlib.sha256).hexdigest()


def sign(*parts: str) -> bytes:
    return hmac.new(os.environ["BP_LOGIN_SECRET"].encode(), "|".join(parts).encode(), hashlib.sha256).digest()


def seal(token: str, challenge: str) -> str:
    """브라우저에서 앱으로 넘기는 2분짜리 표. 주소에 드러나도 로그인을 시작한 앱의 쿠키가 없으면 쓸 수 없다."""
    head = f"{secrets.token_urlsafe(16)}.{int(time.time()) + TICKET_SECONDS}"
    body = bytes(a ^ b for a, b in zip(bytes.fromhex(token[len(MARK) :]), sign("pad", head, challenge))).hex()  # noqa: B905 둘 다 32바이트다
    return f"{head}.{body}.{sign('tag', head, body, challenge).hex()}"


def unseal(ticket: str, challenge: str) -> str | None:
    nonce, until, body, tag = (ticket.split(".") + [""] * 4)[:4]
    head = f"{nonce}.{until}"
    if not hmac.compare_digest(tag.encode(), sign("tag", head, body, challenge).hex().encode()) or int(until) < time.time():
        return None
    return MARK + bytes(a ^ b for a, b in zip(bytes.fromhex(body), sign("pad", head, challenge))).hex()  # noqa: B905


def move(db: psycopg.Connection, old: str, new: str) -> None:
    """로그인 전에 남긴 기록을 계정으로 옮긴다. 같은 책이면 다 읽은 기록을 남긴다."""
    both = {"old": old, "new": new}
    with db.transaction():
        db.execute(
            """insert into my_books (owner_hash, isbn13, title, author, "group", state, stars, note, added_at, done_at)
            select %(new)s, isbn13, title, author, "group", state, stars, note, added_at, done_at from my_books where owner_hash = %(old)s
            on conflict (owner_hash, isbn13) do update
                set state = excluded.state, stars = excluded.stars, note = excluded.note, done_at = excluded.done_at
                where my_books.state = 'want' and excluded.state = 'done'""",
            both,
        )
        db.execute("delete from my_books where owner_hash = %(old)s", both)
        db.execute("update prescriptions set owner_hash = %(new)s where owner_hash = %(old)s", both)
        db.execute(
            """insert into visits_daily (day, owner_hash, count) select day, %(new)s, count from visits_daily where owner_hash = %(old)s
            on conflict (day, owner_hash) do update set count = visits_daily.count + excluded.count""",
            both,
        )
        db.execute("delete from visits_daily where owner_hash = %(old)s", both)


def authorize(request: Request, state: str) -> str:
    back = str(request.url_for("finish"))
    query = {"client_id": os.environ["BP_KAKAO_KEY"], "redirect_uri": back, "response_type": "code", "state": state}
    return f"{AUTH}/authorize?{urlencode(query)}"


@router.get("/login/kakao")
def start(request: Request) -> Response:
    state = secrets.token_urlsafe(24)
    response = RedirectResponse(authorize(request, state), 303)
    session.write(response, request, session.read(request)._replace(state=state))
    return response


def ask_kakao(client: httpx.Client, code: str, back: str, leaving: bool) -> int:
    form = {"grant_type": "authorization_code", "client_id": os.environ["BP_KAKAO_KEY"], "redirect_uri": back, "code": code}
    answer = client.post(f"{AUTH}/token", data={**form, "client_secret": os.environ["BP_KAKAO_SECRET"]}).raise_for_status()
    headers = {"Authorization": f"Bearer {answer.json()['access_token']}"}
    if leaving:
        return client.post(f"{API}/unlink", headers=headers).raise_for_status().json()["id"]
    return client.get(f"{API}/access_token_info", headers=headers).raise_for_status().json()["id"]


@router.post("/v1/login/kakao/start")
def start_app(request: Request) -> Response:
    """앱의 쿠키에 비밀값을 넣고, 브라우저에는 그 값의 해시만 보낸다. 앱과 브라우저는 쿠키가 따로다."""
    now, state = session.read(request), secrets.token_urlsafe(24)
    response = JSONResponse({"url": authorize(request, f"{'bye' if now.leaving else 'app'}.{rx.hashed(state)}")})
    session.write(response, request, now._replace(state=state))
    return response


def back_to_app(request: Request, code: str, kind: str, challenge: str) -> Response:
    """브라우저의 쿠키는 건드리지 않는다. 앱의 쿠키는 앱이 표를 들고 와서 바꾼다."""
    result = {"failed": "1"}
    try:
        if code:
            with httpx.Client(timeout=10) as client:
                kakao_id = ask_kakao(client, code, str(request.url_for("finish")), kind == "bye")
            result = {"left": "1"} if kind == "bye" else {"ticket": seal(token_for(kakao_id), challenge)}
    except (httpx.HTTPError, KeyError, ValueError) as error:
        log.warning("kakao failed %s", type(error).__name__)
    return RedirectResponse(f"{APP}?{urlencode(result)}", 303, headers={"Cache-Control": "no-store"})


class Ticket(BaseModel):
    ticket: str


@router.post("/v1/login/kakao")
def finish_app(request: Request, body: Ticket) -> Response:
    now = session.read(request)
    token = now.state and unseal(body.ticket, rx.hashed(now.state))
    if not token:
        return JSONResponse({"status": "failed"}, 400)
    join(request, now, token)
    log.info("login app")
    response = JSONResponse({"status": "ready"})
    session.write(response, request, session.Session(owner=token))
    return response


def join(request: Request, now: session.Session, token: str) -> None:
    if now.owner and not is_linked(request):  # 다른 계정의 기록은 합치지 않는다
        with rx.connect() as db:
            move(db, rx.owner_hash(request), rx.hashed(token))


@router.get("/login/kakao/back")
def finish(request: Request, code: str = "", state: str = "") -> Response:
    kind, _, challenge = state.partition(".")
    if kind in ("app", "bye") and challenge:
        return back_to_app(request, code, kind, challenge)
    now = session.read(request)
    leaving = now.leaving
    response = RedirectResponse("/" if leaving else "/my?login=failed", 303)
    session.write(response, request, session.Session(owner=now.owner))
    # 남이 만든 로그인 주소를 눌러 내 기록이 남의 계정으로 옮겨지는 일을 막는다
    if not code or not now.state or not hmac.compare_digest(state.encode(), now.state.encode()):
        return response
    try:
        with httpx.Client(timeout=10) as client:
            kakao_id = ask_kakao(client, code, str(request.url_for("finish")), leaving)
    except (httpx.HTTPError, KeyError, ValueError) as error:
        log.warning("kakao failed %s", type(error).__name__)
        return response
    if leaving:
        return response
    token = token_for(kakao_id)
    join(request, now, token)
    log.info("login")
    response = RedirectResponse("/my?login=done", 303)
    session.write(response, request, session.Session(owner=token))
    return response


@router.post("/logout")
def logout(request: Request) -> Response:
    response = RedirectResponse("/my", 303)
    session.write(response, request, session.Session())
    return response
