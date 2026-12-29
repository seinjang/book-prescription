"""국립중앙도서관 사서추천도서 10년치를 data/books.json에 받아 둔다.

실행: python scripts/fetch_books.py
추천 글이 들어 있어 data/는 커밋하지 않는다. 목차와 표지는 받지 않는다.
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from datetime import date

from check_sources import CATEGORIES, PICKS_URL, ROOT, SourceError, fetch, load_keys, parse_picks, summarize

OUT = ROOT / "data" / "books.json"
YEARS = 10
PAGE = 100


def kdc(call_number: str) -> str:
    """청구기호에서 분류 번호만 남긴다. '863-17-49=2' -> '863'"""
    found = re.search(r"(?<!\d)\d{3}(?:\.\d+)?", call_number)
    return found.group() if found else ""


def choose(books: list[dict]) -> list[dict]:
    """쓸 수 있는 책만 ISBN마다 하나씩 남긴다."""
    chosen = {}
    for book in books:
        book = {**book, "kdc": kdc(book["kdc"])}
        if summarize([book])["usable"]:
            chosen.setdefault(book["isbn13"], book)
    return list(chosen.values())


def fetch_category(key: str, code: str, today: date) -> list[dict]:
    period = {"start_date": f"{today.year - YEARS}0101", "end_date": f"{today:%Y%m%d}"}
    books, total = [], 1
    while len(books) < total:
        rows = {"startRowNumApi": len(books) + 1, "endRowNumApi": len(books) + PAGE}
        total, page = parse_picks(fetch(PICKS_URL, {"key": key, "drCode": code, **rows, **period}))
        if total and not page:
            raise SourceError(f"{CATEGORIES[code]}: {total}권 중 {len(books)}권만 받았습니다.")
        books += page
    return books


def run() -> list[dict]:
    key = load_keys(ROOT / ".env")[1]
    if not key:
        raise SourceError(".env에 BP_NL_KEY 값이 없습니다.")
    received = [book for code in CATEGORIES for book in fetch_category(key, code, date.today())]
    books = choose(received)
    print(f"받은 책 {len(received)}권, 쓸 수 있는 책 {len(books)}권")
    return books


if __name__ == "__main__":
    try:
        books = run()
    except SourceError as error:
        sys.exit(f"수집 중단: {error}")
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(books, ensure_ascii=False, indent=1), encoding="utf-8")
    print("분류별:", dict(sorted(Counter(book["kdc"][0] + "00" for book in books).items())))
    print(f"저장 위치: {OUT}")
