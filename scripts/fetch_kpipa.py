"""한국출판문화산업진흥원 추천도서(문체부 '사서의 책장')를 받아 ISBN을 채우고 data/books_kpipa.json에 저장한다.

실행: python scripts/fetch_kpipa.py
ISBN은 국립중앙도서관 서지 검색으로 찾는다. 찾은 결과는 남겨 두어 중간에 끊겨도 이어서 한다.
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import xml.etree.ElementTree as ET
from collections import Counter

import httpx
from build_profiles import BOOKS, KPIPA, load_env
from check_sources import MIN_DESCRIPTION, ROOT, SourceError, plain_text

SHELF_URL = "https://api.kcisa.kr/openapi/service/rest/convergence2018/conver6"
ISBN_URL = "https://www.nl.go.kr/seoji/SearchApi.do"
FOUND = ROOT / "data" / "kpipa_isbn.json"
PAGE = 500
ADULT = "012"  # ISBN 부가기호 첫 자리: 교양, 실용, 여성. 청소년(4), 학습(5, 6), 아동(7), 전문(9)은 뺀다


def key(text: str) -> str:
    return re.sub(r"[\W_]+", "", text).lower()


def main_title(title: str) -> str:
    return re.split(r"[:(=]", plain_text(title))[0].strip()


def first_author(author: str) -> str:
    """'주디스 브라운/ 임병철' -> '주디스 브라운'"""
    return re.split(r"[/,;(·]", re.sub(r"^(지은이|저자|글)\s*[:：]?\s*", "", plain_text(author)))[0].strip()


def match(book: dict, records: list[dict]) -> dict | None:
    """제목, 저자, 출판사가 모두 맞는 종이책. 여러 판이면 추천받은 때와 가장 가까운 것을 고른다."""
    title, author, publisher = key(main_title(book["title"])), key(first_author(book["author"]))[:3], key(book["publisher"])
    if not (title and author and publisher):
        return None
    same = [
        r
        for r in records
        if title in key(r["TITLE"])
        and author in key(r["AUTHOR"])
        and (publisher[:3] in key(r["PUBLISHER"]) or (key(r["PUBLISHER"])[:3] or "-") in publisher)
        and re.fullmatch(r"97[89]\d{10}", r.get("EA_ISBN") or "")
        and r.get("EBOOK_YN") != "Y"
    ]
    year = int(book["year"] or 0)
    return min(same, key=lambda r: abs(int((r["PUBLISH_PREDATE"] or "0")[:4] or 0) - year), default=None)


def fetch_shelf(client: httpx.Client) -> list[dict]:
    books, page = [], 1
    while True:
        params = {"serviceKey": os.environ["BP_CULTURE_KEY"], "numOfRows": PAGE, "pageNo": page}
        try:
            items = list(ET.fromstring(client.get(SHELF_URL, params=params).content).iter("item"))
        except (httpx.HTTPError, ET.ParseError) as error:
            raise SourceError(f"사서의 책장 요청 실패: {type(error).__name__}") from None
        ours = [item for item in items if (item.findtext("collectionDb") or "").startswith("한국출판문화산업진흥원")]
        for item in ours:
            names = {"title": "title", "author": "rights", "publisher": "affiliation", "description": "description"}
            book = {new: plain_text(item.findtext(old)) for new, old in names.items()}
            books.append({**book, "year": (item.findtext("issuedDate") or "")[:4]})
        if not items or not ours:  # 진흥원 자료가 맨 앞에 모여 있다
            return books
        page += 1


def search(client: httpx.Client, book: dict) -> dict | None:
    title = main_title(book["title"])
    for extra in ({}, {"publisher": book["publisher"]}):
        params = {"cert_key": os.environ["BP_NL_KEY"], "result_style": "json", "page_no": 1, "page_size": 100, "title": title, **extra}
        for wait in (3, 15, 60, None):  # 서버가 가끔 연결을 끊는다
            try:
                records = client.get(ISBN_URL, params=params).json().get("docs") or []
                break
            except (httpx.HTTPError, ValueError) as error:
                if wait is None:
                    raise SourceError(f"서지 검색 실패: {type(error).__name__}") from None
                time.sleep(wait)
        found = match(book, records)
        if found or len(records) < 100:  # 결과가 넘칠 때만 출판사로 좁혀 다시 찾는다
            return found
    return None


def run() -> list[dict]:
    have = {key(main_title(book["title"])) for book in json.loads(BOOKS.read_text(encoding="utf-8"))}
    found = json.loads(FOUND.read_text(encoding="utf-8")) if FOUND.exists() else {}
    chosen, count = {}, Counter()
    with httpx.Client(timeout=60) as client:
        shelf = {}
        for book in fetch_shelf(client):
            if len(book["description"]) >= MIN_DESCRIPTION and key(main_title(book["title"])) not in have:
                shelf.setdefault(key(book["title"] + first_author(book["author"])), book)
        for index, (name, book) in enumerate(shelf.items(), 1):
            if name not in found:
                record = search(client, book) if book["publisher"] else None
                found[name] = record and {"isbn13": record["EA_ISBN"], "code": record.get("EA_ADD_CODE") or ""}
                if index % 20 == 0:
                    FOUND.write_text(json.dumps(found, ensure_ascii=False), encoding="utf-8")
                    print(f"{index}/{len(shelf)}", flush=True)
                time.sleep(0.1)
            record = found[name]
            kind = "ISBN 없음" if not record else "어른 책" if record["code"][:1] in tuple(ADULT) else "어린이, 청소년, 전문"
            count[kind] += 1
            if kind == "어른 책":
                kept = {field: book[field] for field in ("title", "author", "description", "year")}
                chosen.setdefault(record["isbn13"], {"isbn13": record["isbn13"], "kdc": record["code"][2:], **kept})
    FOUND.write_text(json.dumps(found, ensure_ascii=False), encoding="utf-8")
    print(f"겹치지 않는 책 {len(shelf)}권: {dict(count)}")
    return list(chosen.values())


if __name__ == "__main__":
    try:
        load_env()
        if not os.environ.get("BP_CULTURE_KEY") or not os.environ.get("BP_NL_KEY"):
            raise SourceError(".env에 BP_CULTURE_KEY나 BP_NL_KEY 값이 없습니다.")
        books = run()
    except SourceError as error:
        sys.exit(f"수집 중단: {error}")
    KPIPA.write_text(json.dumps(books, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"저장한 책 {len(books)}권: {KPIPA}")
