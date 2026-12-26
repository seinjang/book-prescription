from __future__ import annotations

import logging
import random
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.exceptions import HTTPException as StarletteHTTPException

from .symptoms import GROUPS, SYMPTOMS, Symptom

HERE = Path(__file__).parent
BY_SLUG = {s.slug: s for s in SYMPTOMS}
ON_SHELF = 6

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
log = logging.getLogger("cabinet")

app = FastAPI(title="책 처방전", docs_url=None, redoc_url=None, openapi_url=None)
app.mount("/static", StaticFiles(directory=HERE / "static"), name="static")
templates = Jinja2Templates(directory=HERE / "templates")
templates.env.globals["groups"] = GROUPS


def find(slug: str) -> Symptom:
    if slug not in BY_SLUG:
        raise HTTPException(404)
    return BY_SLUG[slug]


@app.get("/healthz")
def healthz() -> dict:
    return {"status": "ok"}


@app.get("/")
def cabinet(request: Request, seen: str = ""):
    """물약을 무작위로 진열한다. seen에 방금 본 증상을 쉼표로 적으면 그 밖의 것부터 고른다."""
    skip = set(seen.split(","))
    shuffled = random.sample(SYMPTOMS, len(SYMPTOMS))
    shelf = sorted(shuffled, key=lambda s: s.slug in skip)[:ON_SHELF]
    return templates.TemplateResponse(request, "cabinet.html", {"symptoms": shelf})


@app.get("/symptoms/{slug}/brew")
def brew(request: Request, slug: str):
    symptom = find(slug)
    log.info("brew %s", slug)
    return templates.TemplateResponse(request, "brew.html", {"s": symptom, "g": GROUPS[symptom.group]})


@app.get("/symptoms/{slug}")
def prescription(request: Request, slug: str):
    symptom = find(slug)
    shared = request.query_params.get("from") == "share"
    # 방문자를 구분하는 값은 남기지 않는다
    log.info("view %s %s", slug, "share" if shared else "direct")
    context = {"s": symptom, "g": GROUPS[symptom.group], "shared": shared}
    return templates.TemplateResponse(request, "prescription.html", context)


@app.post("/symptoms/{slug}/share", status_code=204)
def share(slug: str) -> Response:
    find(slug)
    log.info("share %s", slug)
    return Response(status_code=204)


@app.exception_handler(StarletteHTTPException)
def http_error(request: Request, error: StarletteHTTPException):
    if error.status_code != 404:
        return Response(status_code=error.status_code, headers=error.headers)
    return templates.TemplateResponse(request, "404.html", {}, status_code=404)
