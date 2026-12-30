"""카카오 로그인. 서재를 다른 기기에서도 열 수 있게 묶는다. 이름과 이메일은 받지 않고 회원번호도 저장하지 않는다."""

from __future__ import annotations

import hashlib
import hmac
import logging
import os
import secrets
from urllib.parse import urlencode

import httpx
import psycopg
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse, Response

from . import rx

log = logging.getLogger("login")
AUTH = "https://kauth.kakao.com/oauth"
API = "https://kapi.kakao.com/v1/user"
STATE = "bp_state"
LEAVE = "bp_leave"
MARK = "k."  # 로그인한 쿠키는 이 글자로 시작한다


def is_open() -> bool:
    return rx.is_open() and all(os.environ.get(name) for name in ("BP_KAKAO_KEY", "BP_KAKAO_SECRET", "BP_LOGIN_SECRET"))


def must_be_open() -> None:
    if not is_open():
        raise HTTPException(404)


router = APIRouter(dependencies=[Depends(must_be_open)])


def is_linked(request: Request) -> bool:
    return request.cookies.get(rx.OWNER, "").startswith(MARK)


def token_for(kakao_id: int) -> str:
    """같은 사람이면 어느 기기에서든 같은 쿠키가 나온다. BP_LOGIN_SECRET이 바뀌면 모두 서재를 잃는다."""
    # shortcut: 기기마다 쿠키가 같아 한 기기만 골라 내보낼 수 없다. 그 기능이 필요하면 로그인 테이블을 만든다
    return MARK + hmac.new(os.environ["BP_LOGIN_SECRET"].encode(), str(kakao_id).encode(), hashlib.sha256).hexdigest()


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


@router.get("/login/kakao")
def start(request: Request) -> Response:
    state = secrets.token_urlsafe(24)
    back = str(request.url_for("finish"))
    query = {"client_id": os.environ["BP_KAKAO_KEY"], "redirect_uri": back, "response_type": "code", "state": state}
    response = RedirectResponse(f"{AUTH}/authorize?{urlencode(query)}", 303)
    response.set_cookie(STATE, state, max_age=600, httponly=True, secure=request.url.scheme == "https", samesite="lax")
    return response


def ask_kakao(client: httpx.Client, code: str, back: str, leaving: bool) -> int:
    form = {"grant_type": "authorization_code", "client_id": os.environ["BP_KAKAO_KEY"], "redirect_uri": back, "code": code}
    answer = client.post(f"{AUTH}/token", data={**form, "client_secret": os.environ["BP_KAKAO_SECRET"]}).raise_for_status()
    headers = {"Authorization": f"Bearer {answer.json()['access_token']}"}
    if leaving:
        return client.post(f"{API}/unlink", headers=headers).raise_for_status().json()["id"]
    return client.get(f"{API}/access_token_info", headers=headers).raise_for_status().json()["id"]


@router.get("/login/kakao/back")
def finish(request: Request, code: str = "", state: str = "") -> Response:
    leaving = LEAVE in request.cookies
    response = RedirectResponse("/" if leaving else "/my?login=failed", 303)
    response.delete_cookie(STATE)
    response.delete_cookie(LEAVE)
    # 남이 만든 로그인 주소를 눌러 내 기록이 남의 계정으로 옮겨지는 일을 막는다
    if not code or not hmac.compare_digest(state.encode(), request.cookies.get(STATE, " ").encode()):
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
    if request.cookies.get(rx.OWNER) and not is_linked(request):  # 다른 계정의 기록은 합치지 않는다
        with rx.connect() as db:
            move(db, rx.owner_hash(request), rx.hashed(token))
    log.info("login")
    response.headers["location"] = "/my?login=done"
    rx.remember(response, request, token)
    return response


@router.post("/logout")
def logout() -> Response:
    response = RedirectResponse("/my", 303)
    response.delete_cookie(rx.OWNER)
    return response
