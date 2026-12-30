"""도서관 정보나루에서 책을 가진 도서관과 대출 여부를 찾는다. 한 번 받은 답은 저장해 두고 다시 쓴다."""

import html
import json
import os

import httpx
import psycopg

from .limits import TODAY

URL = "https://data4library.kr/api/"
CALLS_PER_DAY = 400  # 정보나루 한도는 하루 500번이다
KEEP_DAYS = 7  # 소장 도서관은 천천히 바뀐다. 대출 여부는 매일 바뀌어 하루만 쓴다
REGIONS = {
    "11": "서울", "21": "부산", "22": "대구", "23": "인천", "24": "광주", "25": "대전", "26": "울산", "29": "세종", "31": "경기",
    "32": "강원", "33": "충북", "34": "충남", "35": "전북", "36": "전남", "37": "경북", "38": "경남", "39": "제주",
}  # fmt: skip
OLD_NAMES = {"충청북": "33", "충청남": "34", "전라북": "35", "전라남": "36", "경상북": "37", "경상남": "38"}


class LibraryError(Exception):
    """인증키가 든 주소가 섞이지 않도록 이유만 담는다."""


def _ask(db: psycopg.Connection, client: httpx.Client, key: str, name: str, params: dict, pick, days: int = KEEP_DAYS) -> object:
    """key로 days일 안에 받은 답이 있으면 그대로 쓰고, 없으면 물어보고 pick으로 필요한 것만 남겨 저장한다."""
    saved = db.execute(f"select body from library_cache where key = %s and day > {TODAY} - %s", (key, days)).fetchone()
    if saved:
        return saved[0]
    db.execute(f"insert into usage_daily (day) values ({TODAY}) on conflict do nothing")
    if not db.execute(
        f"update usage_daily set library_calls = library_calls + 1 where day = {TODAY} and library_calls < {CALLS_PER_DAY} returning day"
    ).fetchone():
        raise LibraryError("오늘 조회 한도 초과")
    try:
        query = {"authKey": os.environ["BP_DATA4LIBRARY_KEY"], "format": "json", **params}
        response = client.get(URL + name, params=query, timeout=10)
        body = pick(response.json()["response"])
    except (httpx.HTTPError, ValueError, KeyError, TypeError) as error:
        raise LibraryError(f"조회 실패: {type(error).__name__}") from None
    db.execute(
        "insert into library_cache values (%s, " + TODAY + ", %s) on conflict (key) do update set day = excluded.day, body = excluded.body",
        (key, json.dumps(body, ensure_ascii=False)),
    )
    db.execute(f"delete from library_cache where day <= {TODAY} - {KEEP_DAYS}")
    return body


def region_of(address: str) -> str:
    """주소의 첫 낱말로 시도를 찾는다. '경기도 광주시'를 광주로 읽지 않게 앞부분만 본다."""
    names = {**{name: code for code, name in REGIONS.items()}, **OLD_NAMES}
    return next((code for name, code in names.items() if address.startswith(name)), "")


def places(db: psycopg.Connection, client: httpx.Client) -> list:
    """[위도, 경도, 시도 코드] 목록. 브라우저가 사용자의 시도를 스스로 찾는 데 쓴다."""

    def pick(body: dict) -> list:
        libs = [row["lib"] for row in body["libs"] if row["lib"].get("latitude") and row["lib"].get("address")]  # 주소가 없는 도서관이 있다
        rows = [[round(float(x["latitude"]), 3), round(float(x["longitude"]), 3), region_of(x["address"])] for x in libs]
        return [row for row in rows if row[2]]

    return _ask(db, client, "places", "libSrch", {"pageNo": 1, "pageSize": 3000}, pick)


def holders(db: psycopg.Connection, client: httpx.Client, isbn: str, region: str) -> list[dict]:
    def pick(body: dict) -> list:
        fields = {"code": "libCode", "name": "libName", "address": "address", "tel": "tel", "closed": "closed", "url": "homepage"}
        rows = []
        for lib in (row["lib"] for row in body["libs"]):
            row = {new: html.unescape(lib.get(old) or "") for new, old in fields.items()}
            rows.append({**row, "lat": float(lib.get("latitude") or 0), "lng": float(lib.get("longitude") or 0)})
        return rows

    params = {"isbn": isbn, "region": region, "pageNo": 1, "pageSize": 1000}
    return _ask(db, client, f"holders:{isbn}:{region}", "libSrchByBook", params, pick)


def available(db: psycopg.Connection, client: httpx.Client, isbn: str, library: str) -> bool:
    """어제 기준으로 빌릴 수 있었는지."""

    def pick(body: dict) -> bool:
        return body["result"]["loanAvailable"] == "Y"

    return _ask(db, client, f"loan:{isbn}:{library}", "bookExist", {"isbn13": isbn, "libCode": library}, pick, days=1)
