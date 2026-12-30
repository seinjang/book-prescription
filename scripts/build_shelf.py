"""약장의 물약마다 어울리는 책을 골라 처방 문구를 쓰고 server/app/shelf.json에 더한다.

실행: python scripts/build_shelf.py [물약 이름...]
물약마다 첫 책은 직접 고른 것이라 바꾸지 않는다. 결과는 사람이 읽고 고친 뒤 커밋한다.
"""

from __future__ import annotations

import json
import os
import re
import sys

import httpx
import psycopg
from build_profiles import llm, load_env, rest  # server 폴더를 찾게 해 주므로 app보다 먼저 부른다

# isort: split
from app.engine import describe
from app.symptoms import SYMPTOMS
from check_sources import ROOT, SourceError
from pydantic import BaseModel, Field

SHELF = ROOT / "server" / "app" / "shelf.json"
CANDIDATES = 40
BOOKS = 8  # 물약 하나에 둘 책 수

SYSTEM = f"""너는 책을 처방하는 도서관 사서다. 물약 하나에 진열할 책을 후보에서 {BOOKS + 2}권 고르고 처방 문구를 한국어 존댓말로 쓴다.
이 문구는 같은 물약을 고른 모든 사람이 읽는다.

고르기:
- 고민과 분명히 이어지는 책만 고른다. 이어지는 책이 적으면 적게 고른다.
- 서로 다른 매력의 책을 섞는다. 가벼운 책과 묵직한 책을 함께 둔다.
- 어른 누구나 읽을 만한 책을 고른다. 학술서, 교사용 책, 특정 직업만을 위한 책은 뺀다.
- 자살이나 자해를 다룬다고 알고 있는 책은 고르지 않는다.
- 가장 잘 어울리는 책부터 적는다.

쓰기:
- why: 이 책이 어떤 책이고 이 고민에 왜 좋은지. 한두 문장, 80자 안팎, "~예요/~해요" 말투. 후보에 적힌 내용만 쓰고 줄거리를 지어내지 않는다.
- dose: 복용법. 언제 어떻게 읽을지 장면이 그려지게 20자 안팎. 예: "일요일 저녁, 단편 하나씩", "휴대폰은 다른 방에, 30분씩"
- side: 부작용. 읽고 나서 생길 만한 귀엽고 구체적인 변화 20자 안팎. 예: "월급날이 더 기다려질 수 있음", "편의점에서 먼저 인사하게 됨"
- dose와 side는 책마다 다르게 쓴다. "마음이 편안해짐"처럼 흔한 말은 쓰지 않는다.
- 이별처럼 무거운 고민이면 농담하지 않고 다정하게 쓴다.
- 병이 낫는다거나 치료된다고 쓰지 않는다."""


class Choice(BaseModel):
    number: int
    why: str
    dose: str
    side: str


class Choices(BaseModel):
    books: list[Choice] = Field(description="잘 어울리는 순서")


def display_author(author: str) -> str:
    """'데버라 워런 지음 ;홍한결 옮김' -> '데버라 워런'"""
    first = re.split(r"[;/]", author)[0]
    return re.sub(r"^\s*(?:지은이|글쓴이|저자|글)\s*[:：]\s*|\s*(?:지음|지은이|글|씀|저)\s*$", "", first).strip()


def run(only: list[str]) -> None:
    llm.TIMEOUT = 90  # 문구를 한꺼번에 써서 오래 걸린다
    shelf = json.loads(SHELF.read_text(encoding="utf-8"))
    with psycopg.connect(os.environ["DATABASE_URL"], autocommit=True, prepare_threshold=None) as db, httpx.Client() as client:
        todo = [s for s in SYMPTOMS if (s.slug in only if only else len(shelf.get(s.slug, [])) < 2)]
        vectors = llm.embed(client, [llm.query_text(s.worry) for s in todo]) if todo else []
        for symptom, vector in zip(todo, vectors):  # noqa: B905 embed가 개수를 확인한다
            mine = [book for book in shelf.get(symptom.slug, []) if book["cover"] == symptom.slug]
            used = [book["isbn"] for slug, books in shelf.items() if slug != symptom.slug for book in books] + [b["isbn"] for b in mine]
            rows = db.execute(
                """select isbn13, title, author, profile from books where active and "group" = %s and isbn13 <> all(%s)
                order by embedding <=> %s::vector limit %s""",
                (symptom.group, used, str(vector), CANDIDATES),
            ).fetchall()
            books = [{"isbn": i, "group": symptom.group, "title": t, "author": a, **p} for i, t, a, p in rows]
            listed = [describe(number, book) for number, book in enumerate(books, 1)]
            text = "\n".join([f"물약 이름: {symptom.name}", f"고민: {symptom.worry}", "후보:", *listed])
            answer, _ = llm.complete_json(client, SYSTEM, text, Choices)
            for choice in answer.books:
                book = books[choice.number - 1] if 1 <= choice.number <= len(books) else None
                if book and len(mine) < BOOKS and book["isbn"] not in [b["isbn"] for b in mine]:
                    mine.append(
                        {
                            **{"isbn": book["isbn"], "title": book["title"], "author": display_author(book["author"])},
                            **choice.model_dump(exclude={"number"}),
                            **{"weight": book["weight"], "cover": book["isbn"]},
                        }
                    )
            shelf[symptom.slug] = mine
            SHELF.write_text(json.dumps(shelf, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print(symptom.name, len(mine), flush=True)
            rest()


if __name__ == "__main__":
    try:
        load_env()
        run(sys.argv[1:])
    except (SourceError, llm.LLMError) as error:
        sys.exit(f"중단: {error}. 다시 실행하면 이어서 합니다.")
    except psycopg.Error as error:
        sys.exit(f"중단: DB 오류 {type(error).__name__}")
