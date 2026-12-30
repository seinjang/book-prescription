from __future__ import annotations

import logging
import os
import random
from pathlib import Path

import psycopg
from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException

from . import login, mybooks, rx
from .libraries import REGIONS
from .origin import Origin
from .symptoms import GROUPS, SHELF, SYMPTOMS, Symptom, swap
from .templating import templates

HERE = Path(__file__).parent
BY_SLUG = {s.slug: s for s in SYMPTOMS}
ON_SHELF = 6
# 선물에 붙이는 한마디. 직접 쓰게 하면 우리 화면이 괴롭힘이나 사기 문구에 쓰일 수 있어 고르게만 한다
SAYS = ["요즘 네 생각이 나서 골랐어", "이 책 읽고 같이 얘기하자", "수고한 너에게 주는 한 권", "그냥, 네가 좋아할 것 같아서"]

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)  # 요청 주소를 남기는데 정보나루 주소에는 인증키가 있다
log = logging.getLogger("cabinet")

app = FastAPI(title="책 처방전", docs_url=None, redoc_url=None, openapi_url=None)
app.add_middleware(Origin)
app.mount("/static", StaticFiles(directory=HERE / "static"), name="static")
app.include_router(rx.router)
app.include_router(mybooks.router)
app.include_router(login.router)
templates.env.globals["login_open"] = login.is_open


def find(slug: str) -> Symptom:
    if slug not in BY_SLUG:
        raise HTTPException(404)
    return BY_SLUG[slug]


@app.get("/status")  # /healthz는 Cloud Run이 가로챈다
def status(request: Request) -> dict:
    return {"status": "ok", "forwarded_host": request.headers.get("x-forwarded-host")}


@app.get("/sw.js")
def service_worker():
    """/static 아래에 두면 다른 화면을 맡을 수 없어 맨 위에서 내보낸다."""
    return FileResponse(HERE / "static/sw.js", headers={"Cache-Control": "no-cache"})


@app.get("/")
def cabinet(request: Request, seen: str = ""):
    """물약을 무작위로 진열한다. seen에 방금 본 증상을 쉼표로 적으면 그 밖의 것부터 고른다."""
    if request.query_params.get("from") == "app":
        log.info("open app")
    skip = set(seen.split(",")) & set(BY_SLUG)
    if len(skip) == len(SYMPTOMS):  # 다 봤으면 처음부터
        skip = set()
    shuffled = random.sample(SYMPTOMS, len(SYMPTOMS))
    shelf = sorted(shuffled, key=lambda s: s.slug in skip)[:ON_SHELF]
    viewed = [*skip, *(s.slug for s in shelf if s.slug not in skip)]
    return templates.TemplateResponse(request, "cabinet.html", {"symptoms": shelf, "seen": viewed, "worry": rx.is_open()})


@app.get("/symptoms/{slug}/brew")
def brew(request: Request, slug: str):
    symptom = find(slug)
    log.info("brew %s", slug)
    book = random.choice(SHELF[slug])  # 같은 물약이라도 누를 때마다 다른 책이 나온다
    return templates.TemplateResponse(request, "brew.html", {"s": symptom, "g": GROUPS[symptom.group], "book": book})


@app.get("/about")
def about(request: Request):
    context = {"worry": rx.is_open(), "login": login.is_open(), "contact": os.environ.get("BP_CONTACT")}
    return templates.TemplateResponse(request, "about.html", context)


@app.get("/gift/{slug}")
def gift(request: Request, slug: str, book: str = ""):
    """선물 받은 사람이 보는 처방전. 증상 이름은 받는 사람을 놀릴 수 있어 보여 주지 않는다."""
    return show(request, slug, book, "gift")


@app.get("/symptoms/{slug}")
def prescription(request: Request, slug: str, book: str = ""):
    return show(request, slug, book, "share" if request.query_params.get("from") == "share" else "direct")


def show(request: Request, slug: str, book: str, came: str):
    symptom = find(slug)
    # 방문자를 구분하는 값은 남기지 않는다
    log.info("view %s %s", slug, came)
    books = SHELF[slug]
    chosen = next((b for b in books if b.isbn == book), books[0])
    swaps = {reason: swap(books, chosen, reason).isbn for reason in ("read", "heavy", "light", "other")}
    context = {
        "s": symptom, "g": GROUPS[symptom.group], "b": chosen, "swaps": swaps if len(books) > 1 else {},
        "shared": came != "direct", "gift": came == "gift", "says": SAYS, "finder": rx.is_open(), "regions": REGIONS,
    }  # fmt: skip
    return templates.TemplateResponse(request, "prescription.html", context)


@app.post("/symptoms/{slug}/share", status_code=204)
def share(slug: str) -> Response:
    find(slug)
    log.info("share %s", slug)
    return Response(status_code=204)


def not_found(request: Request):
    page = templates.TemplateResponse(request, "404.html", {}, status_code=404)
    page.headers["Cache-Control"] = "no-store"  # 앞단이 404를 10분 저장하면 막 공유한 처방전도 열리지 않는다
    return page


@app.exception_handler(StarletteHTTPException)
def http_error(request: Request, error: StarletteHTTPException):
    if error.status_code != 404:
        return Response(status_code=error.status_code, headers=error.headers)
    return not_found(request)


@app.exception_handler(RequestValidationError)
def bad_request(request: Request, error: RequestValidationError):
    if request.method == "GET":
        return not_found(request)
    return JSONResponse({"status": "invalid"}, 422)  # 기본 응답에는 보낸 글이 그대로 들어 있어 쓰지 않는다


@app.exception_handler(psycopg.Error)
def database_error(request: Request, error: psycopg.Error):
    log.warning("database %s", type(error).__name__)
    return Response("잠시 뒤 다시 열어 주세요.", 503, media_type="text/plain; charset=utf-8")
