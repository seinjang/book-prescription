"""도서 데이터 표본 점검. 책 소개 원문은 저장하지 않고 요약만 남긴다.

실행: python scripts/check_sources.py
"""

from __future__ import annotations

import html
import json
import re
import sys
import time
import xml.etree.ElementTree as ET
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent.parent
RESULT = ROOT / "docs" / "data-check-result.md"
PICKS_URL = "https://www.nl.go.kr/NL/search/openApi/saseoApi.do"
D4L_URL = "https://data4library.kr/api/"
CATEGORIES = {"11": "문학", "6": "인문과학", "5": "사회과학", "4": "자연과학"}
MIN_DESCRIPTION = 100


class SourceError(Exception):
    pass


def load_keys(path: Path) -> tuple[str, str]:
    if not path.exists():  # 메모장은 .env를 .env.txt로 저장하기도 한다
        path = path.with_name(".env.txt")
    if not path.exists():
        raise SourceError(".env 파일이 없습니다. .env.example을 복사해 키를 넣어 주세요.")
    values = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            name, value = line.split("=", 1)
            values[name.strip()] = value.strip().strip("'\"")
    if not values.get("BP_DATA4LIBRARY_KEY"):
        raise SourceError(".env에 BP_DATA4LIBRARY_KEY 값이 없습니다.")
    return values["BP_DATA4LIBRARY_KEY"], values.get("BP_NL_KEY", "")


def fetch(url: str, params: dict) -> str:
    try:
        with urlopen(f"{url}?{urlencode(params)}", timeout=20) as response:
            return response.read().decode("utf-8")
    except (OSError, UnicodeDecodeError) as error:
        # 원래 예외에는 키가 든 주소가 있을 수 있어 종류만 남긴다
        code = getattr(error, "code", "")
        raise SourceError(f"{url} 요청 실패: {type(error).__name__} {code}".strip()) from None


def plain_text(value: str | None) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", value or "")).split())


def isbn13(value: str | None) -> str:
    found = re.search(r"(?<!\d)97[89]\d{10}(?!\d)", (value or "").replace("-", ""))
    return found.group() if found else ""


def parse_picks(xml: str) -> tuple[int, list[dict]]:
    try:
        root = ET.fromstring(xml.strip())
    except ET.ParseError:
        raise SourceError("사서추천도서 응답이 XML이 아닙니다.") from None
    total = root.findtext(".//totalCount")
    if total is None:
        raise SourceError(f"사서추천도서 오류: {plain_text(' '.join(root.itertext()))[:200]}")
    books = [
        {
            "isbn13": isbn13(item.findtext("recomisbn")),
            "title": plain_text(item.findtext("recomtitle")),
            "author": plain_text(item.findtext("recomauthor")),
            "kdc": plain_text(item.findtext("recomcallno")),
            "description": plain_text(item.findtext("recomcontens")),  # 실제 응답의 철자
        }
        for item in root.iter()
        if item.find("recomtitle") is not None
    ]
    if int(total) and not books:
        raise SourceError("사서추천도서 응답 형식이 예상과 다릅니다.")
    return int(total), books


def data4library_body(data: dict) -> dict:
    body = data.get("response")
    if not isinstance(body, dict):
        raise SourceError("정보나루 응답 형식이 예상과 다릅니다.")
    if body.get("error"):
        raise SourceError(f"정보나루 오류: {body['error']}")
    return body


def data4library(name: str, key: str, **params) -> dict:
    text = fetch(D4L_URL + name, {"authKey": key, "format": "json", **params})
    try:
        return data4library_body(json.loads(text))
    except json.JSONDecodeError:
        raise SourceError("정보나루 응답이 JSON이 아닙니다.") from None


def detail(key: str, isbn: str) -> dict:
    entries = data4library("srchDtlList", key, isbn13=isbn, loaninfoYN="N").get("detail") or []
    book = entries[0].get("book", {}) if entries else {}
    return {
        "isbn13": isbn13(book.get("isbn13")),
        "title": plain_text(book.get("bookname")),
        "author": plain_text(book.get("authors")),
        "kdc": plain_text(book.get("class_no")),
        "description": plain_text(book.get("description")),
    }


def summarize(books: list[dict]) -> dict:
    usable = sum(
        all(book[field] for field in ("isbn13", "title", "author", "kdc"))
        and len(book["description"]) >= MIN_DESCRIPTION
        for book in books
    )
    ratio = usable / len(books) if books else 0.0
    return {"total": len(books), "usable": usable, "usable_ratio": ratio}


def loan_status(key: str, isbn: str) -> str:
    libs = data4library("libSrchByBook", key, isbn=isbn, region=11, pageSize=1).get("libs") or []
    if not libs:
        return "서울 소장 도서관을 찾지 못함"
    result = data4library("bookExist", key, isbn13=isbn, libCode=libs[0]["lib"]["libCode"]).get("result", {})
    return "제공함" if "loanAvailable" in result else "제공하지 않음"


def run() -> str:
    d4l_key, nl_key = load_keys(ROOT / ".env")
    today = date.today()
    picks, available = [], 0
    for code in CATEGORIES if nl_key else ():
        total, books = parse_picks(
            fetch(
                PICKS_URL,
                {
                    "key": nl_key,
                    "startRowNumApi": 1,
                    "endRowNumApi": 13,
                    "start_date": f"{today.year - 5}0101",
                    "end_date": f"{today:%Y%m%d}",
                    "drCode": code,
                },
            )
        )
        picks += books[:13]
        available += total
    picks = picks[:50]

    popular = data4library(
        "loanItemSrch",
        d4l_key,
        startDt=today - timedelta(days=90),
        endDt=today - timedelta(days=1),
        pageNo=1,
        pageSize=50,
    )
    popular_isbns = [isbn13(row["doc"].get("isbn13")) for row in popular.get("docs") or []]

    samples, rows = {}, {}
    if nl_key:
        samples["사서추천 도서"] = [b["isbn13"] for b in picks]
        rows["국립중앙도서관 추천 글만 사용"] = summarize(picks)
    samples["인기 대출 도서"] = popular_isbns
    everything = []
    for label, isbns in samples.items():
        books = []
        for index, isbn in enumerate(isbns, 1):
            print(f"\r{label} {index}/{len(isbns)}", end="", flush=True)
            empty = dict.fromkeys(("isbn13", "title", "author", "kdc", "description"), "")
            books.append(detail(d4l_key, isbn) if isbn else empty)
            time.sleep(0.2)
        print()
        rows[f"정보나루: {label}"] = summarize(books)
        everything += books
    rows["정보나루 전체"] = summarize(everything)

    isbn = next((i for i in popular_isbns if i), "")
    lines = [
        f"# 도서 데이터 점검 결과 ({today})",
        "",
        "| 표본 | 책 수 | 쓸 수 있음 | 비율 |",
        "|---|---|---|---|",
        *(f"| {n} | {r['total']} | {r['usable']} | {r['usable_ratio']:.0%} |" for n, r in rows.items()),
        "",
        f"- 쓸 수 있음: ISBN, 제목, 저자, 분류가 있고 소개가 {MIN_DESCRIPTION}자 이상",
        f"- 최근 5년 사서추천도서: {f'{available}권' if nl_key else '키가 없어 건너뜀'}",
        f"- 도서관별 대출 가능 여부: {loan_status(d4l_key, isbn) if isbn else '확인할 책이 없음'}",
        "",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    try:
        report = run()
    except SourceError as error:
        sys.exit(f"점검 중단: {error}")
    RESULT.parent.mkdir(exist_ok=True)
    RESULT.write_text(report, encoding="utf-8")
    print(report)
    print(f"저장 위치: {RESULT}")
