"""쿠키 하나에 서재 주인과 로그인 진행 상태를 담는다. Firebase Hosting은 __session이라는 쿠키만 서버로 넘긴다."""

from __future__ import annotations

import time
from typing import NamedTuple

from fastapi import Request
from fastapi.responses import Response

NAME = "__session"
LEGACY = "bp_owner"  # 2026-12-30까지 쓰던 쿠키. 1년 뒤에는 남아 있는 것이 없으니 지운다
YEAR = 31536000
LOGIN_SECONDS = 600


class Session(NamedTuple):
    owner: str = ""
    state: str = ""  # 카카오에 다녀오는 동안만 쓴다
    leaving: bool = False  # 기록을 지운 뒤 카카오 연결까지 끊는 중


def read(request: Request) -> Session:
    owner, state, until, leaving = (request.cookies.get(NAME, "").split("~") + [""] * 4)[:4]
    if NAME not in request.cookies:
        owner = request.cookies.get(LEGACY, "")
    if not (until.isascii() and until.isdigit() and int(until) > time.time()):  # 도중에 그만둔 로그인이 나중 로그인에 섞이지 않게 한다
        state = leaving = ""
    return Session(owner, state, leaving == "1")


def write(response: Response, request: Request, session: Session) -> None:
    if LEGACY in request.cookies:
        response.delete_cookie(LEGACY)
    if session == Session():
        response.delete_cookie(NAME)
        return
    until = int(time.time()) + LOGIN_SECONDS if session.state or session.leaving else 0
    value = f"{session.owner}~{session.state}~{until}~{int(session.leaving)}"
    response.set_cookie(NAME, value, max_age=YEAR, httponly=True, secure=request.url.scheme == "https", samesite="lax")
