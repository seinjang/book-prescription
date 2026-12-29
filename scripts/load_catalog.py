"""data의 책과 프로필을 DB에 넣는다. 다시 실행하면 바뀐 책만 새로 넣는다.

실행: python scripts/load_catalog.py
"""

from __future__ import annotations

import json
import os
import re
import sys
import time

import httpx
import psycopg
from build_profiles import VERSION, llm, load_env, read_all, read_books
from check_sources import ROOT, SourceError

BATCH = 50
PAUSE = 35  # 무료 등급은 글 하나를 한 번으로 세므로 분당 100개를 넘지 않게 쉰다
UNSAFE = re.compile(r"자살|자해|목숨을\s*끊|스스로\s*(?:생|목숨|삶)")
UPSERT = """
insert into books (isbn13, title, author, kdc, active, "group", profile, profile_text, embedding)
values (%(isbn13)s, %(title)s, %(author)s, %(kdc)s, true, %(group)s, %(profile)s, %(profile_text)s, %(embedding)s::vector)
on conflict (isbn13) do update set title = excluded.title, author = excluded.author, kdc = excluded.kdc, active = true,
    "group" = excluded."group", profile = excluded.profile, profile_text = excluded.profile_text, embedding = excluded.embedding
"""


def candidates(books: list[dict], profiles: list[dict]) -> list[dict]:
    """추천해도 되는 책만 DB에 넣을 모양으로 만든다. profiles에는 예전 버전도 함께 넣는다."""
    by_isbn = {book["isbn13"]: book for book in books}
    # 힘든 사람에게 건네질 수 있어 자살이나 자해를 다룬 책은 뺀다.
    # AI가 표시를 빠뜨릴 때가 있어 예전 버전과 추천 글에 한 번이라도 나오면 뺀다
    unsafe = {book["isbn13"] for book in books if UNSAFE.search(book["description"])}
    unsafe |= {p["isbn13"] for p in profiles if UNSAFE.search(" ".join(p["cautions"]))}
    rows = []
    for profile in profiles:
        if profile["version"] != VERSION or profile["group"] == "none" or profile["isbn13"] in unsafe:
            continue
        book = by_isbn.get(profile["isbn13"])
        if not book:  # 프로필을 만든 뒤에 걸러진 책
            continue
        fiction = re.match(r"8\d3", book["kdc"])
        kept = {key: profile[key] for key in ("states", "needs", "audience", "weight", "difficulty", "cautions")}
        rows.append(
            {
                **{key: book[key] for key in ("isbn13", "title", "author", "kdc")},
                "group": "warmth" if fiction else profile["group"],
                "profile": json.dumps(kept, ensure_ascii=False),
                "profile_text": llm.document_text(book["title"], ". ".join(profile["states"] + profile["needs"])),
            }
        )
    return rows


def run() -> None:
    rows = candidates(read_books(), read_all())
    with psycopg.connect(os.environ["DATABASE_URL"], autocommit=True) as db, httpx.Client() as client:
        db.execute((ROOT / "server" / "schema.sql").read_text(encoding="utf-8"))
        saved = dict(db.execute("select isbn13, profile_text from books").fetchall())
        todo = [row for row in rows if saved.get(row["isbn13"]) != row["profile_text"]]
        for start in range(0, len(todo), BATCH):
            if start:
                time.sleep(PAUSE)
            batch = todo[start : start + BATCH]
            vectors = llm.embed(client, [row["profile_text"] for row in batch])
            with db.cursor() as cursor:
                pairs = zip(batch, vectors)  # noqa: B905 embed가 개수를 확인한다
                cursor.executemany(UPSERT, [{**row, "embedding": str(vector)} for row, vector in pairs])
            print(f"{start + len(batch)}/{len(todo)}", flush=True)
        db.execute("update books set active = (isbn13 = any(%s))", ([row["isbn13"] for row in rows],))
        for group, count in db.execute('select "group", count(*) from books where active group by 1 order by 1'):
            print(group, count)


if __name__ == "__main__":
    try:
        load_env()
        run()
    except (SourceError, llm.LLMError) as error:
        sys.exit(f"중단: {error}. 다시 실행하면 이어서 합니다.")
    except psycopg.Error as error:
        sys.exit(f"중단: DB 오류 {type(error).__name__}")  # 접속 주소가 섞일 수 있어 종류만 남긴다
