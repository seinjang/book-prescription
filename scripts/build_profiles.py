"""data의 책마다 프로필을 만들어 data/profiles.jsonl에 이어 쓴다. 이미 만든 책은 건너뛴다.

실행: python scripts/build_profiles.py [이번에 만들 권수]
"""

from __future__ import annotations

import json
import os
import random
import re
import sys
import time
from collections import Counter

import httpx
from check_sources import ROOT, SourceError

sys.path.insert(0, str(ROOT / "server"))
from app import llm  # noqa: E402
from app.profile import SYSTEM, VERSION, Profile  # noqa: E402

BOOKS = ROOT / "data" / "books.json"
KPIPA = ROOT / "data" / "books_kpipa.json"
EXCLUDED = ROOT / "data" / "excluded.json"
OUT = ROOT / "data" / "profiles.jsonl"
PAUSE = 4.5  # 무료 등급의 분당 횟수를 넘지 않게 쉰다


def load_env() -> None:
    for line in (ROOT / ".env").read_text(encoding="utf-8-sig").splitlines():
        name, _, value = line.partition("=")
        if name.strip() in ("BP_GEMINI_KEY", "BP_GEMINI_PAID_KEY", "BP_GEMINI_MODEL", "BP_CULTURE_KEY", "BP_NL_KEY", "DATABASE_URL"):
            os.environ[name.strip()] = value.strip().strip("'\"")
    llm.keys[:] = [name for name in ("BP_GEMINI_KEY", "BP_GEMINI_PAID_KEY") if os.environ.get(name)]
    if not llm.keys:
        raise SourceError(".env에 BP_GEMINI_KEY나 BP_GEMINI_PAID_KEY 값이 없습니다.")


def rest() -> None:
    if llm.keys[0] == "BP_GEMINI_KEY":
        time.sleep(PAUSE)


def read_books(everything: bool = False) -> list[dict]:
    """두 출처의 책을 합친다. everything이 아니면 screen_books.py에서 걸러진 책을 뺀다."""
    books = [book for path in (BOOKS, KPIPA) if path.exists() for book in json.loads(path.read_text(encoding="utf-8"))]
    excluded = json.loads(EXCLUDED.read_text(encoding="utf-8")) if EXCLUDED.exists() and not everything else {}

    def keep(book: dict) -> bool:
        reason = excluded.get(book["isbn13"])
        return not reason or (reason == "dated" and re.match("8[1-9]", book["kdc"]))  # 문학은 낡지 않는다

    return list({book["isbn13"]: book for book in reversed(books) if keep(book)}.values())


def read_all() -> list[dict]:
    if not OUT.exists():
        return []
    return [json.loads(line) for line in OUT.read_text(encoding="utf-8").splitlines()]


def read_done() -> list[dict]:
    return [row for row in read_all() if row["version"] == VERSION]


def pending(books: list[dict], done: list[dict]) -> list[dict]:
    """남은 책을 늘 같은 무작위 순서로 돌려준다. 앞의 몇 권만 만들어도 분류가 고르게 섞인다."""
    ready = {row["isbn13"] for row in done}
    shuffled = random.Random(0).sample(books, len(books))
    return [book for book in shuffled if book["isbn13"] not in ready]


def prompt(book: dict) -> str:
    return f"제목: {book['title']}\n저자: {book['author']}\n분류 번호: {book['kdc']}\n추천 글: {book['description']}"


def run(limit: int | None) -> None:
    books = read_books()
    todo = pending(books, read_done())[:limit]
    total, failed = 0.0, 0
    with httpx.Client() as client, OUT.open("a", encoding="utf-8") as out:
        for index, book in enumerate(todo, 1):
            try:
                profile, cost = llm.complete_json(client, SYSTEM, prompt(book), Profile)
            except llm.QuotaError as error:
                print(f"\n멈춤: {error}. 나중에 다시 실행하면 이어서 합니다.")
                break
            except llm.LLMError as error:
                failed += 1
                print(f"\n건너뜀: {book['title']} ({error})")
                continue
            total += cost
            row = {"isbn13": book["isbn13"], "version": VERSION, "model": llm.MODEL, **profile.model_dump()}
            out.write(json.dumps(row, ensure_ascii=False) + "\n")
            out.flush()
            print(f"\r{index}/{len(todo)}", end="", flush=True)
            rest()
    done = read_done()
    print(f"\n완료 {len(done)}/{len(books)}권, 실패 {failed}권, 유료 기준 비용 ${total:.4f}")
    print("처방별:", dict(Counter(row["group"] for row in done)))


if __name__ == "__main__":
    try:
        load_env()
        run(int(sys.argv[1]) if len(sys.argv) > 1 else None)
    except SourceError as error:
        sys.exit(f"중단: {error}")
