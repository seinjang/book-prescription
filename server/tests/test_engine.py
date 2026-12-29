import json
from uuid import uuid4

import pytest
from app import engine, llm
from app.engine import AskBack, Crisis, LimitReached, Need, Pick, Picks, Prescribed

WORRY = "비밀단어 회사에 다니는데 요즘 너무 지쳤어"
QUERIES = dict.fromkeys(engine.GROUPS, "지친 마음")
BASE = {"risk": False, "ambiguous": False, "heavy": False, "group": "warmth", "symptom": "만성 방전", "summary": "지친 마음"}


def picks(*numbers):
    return Picks(picks=[Pick(number=n, reason="이유", dose="밤마다", side="잠이 옴") for n in numbers])


class FakeAI:
    """해석과 고르기를 차례로 답한다."""

    def __init__(self, *choices, **need):
        self.need = Need(**{**BASE, "avoid": [], "queries": QUERIES, **need})
        self.choices = list(choices)
        self.prompts = []

    def complete_json(self, client, system, user, schema):
        self.prompts.append(user)
        return (self.need.model_copy() if schema is Need else self.choices.pop(0)), 0.001

    def embed(self, client, texts):
        return [[1.0] + [0.0] * 767 for _ in texts]


@pytest.fixture
def books(db):
    profile = {"states": ["지침"], "needs": ["쉼"], "audience": "누구나", "weight": 1, "difficulty": 1, "cautions": []}
    for n, group in enumerate(engine.GROUPS):
        db.execute(
            """insert into books (isbn13, title, author, kdc, active, "group", profile, profile_text, embedding)
            values (%s, %s, '저자', '800', true, %s, %s, '', %s::vector)""",
            (str(n), f"책 {group}", group, json.dumps(profile), str([1.0] + [0.0] * 767)),
        )


@pytest.fixture
def run(db, books, monkeypatch):
    def call(ai, text=WORRY, answer=None, owner="owner"):
        monkeypatch.setattr(llm, "complete_json", ai.complete_json)
        monkeypatch.setattr(llm, "embed", ai.embed)
        return engine.prescribe(db, None, text, answer, owner, uuid4())

    return call


def count(db, table="prescriptions"):
    return db.execute(f"select count(*) from {table}").fetchone()[0]


def test_saves_needed_group_first(db, run):
    result = run(FakeAI(picks(4, 1)))  # 용기, 온기 순서로 골라도 온기가 앞이다
    assert isinstance(result, Prescribed)
    groups = db.execute('select "group" from prescription_items order by id').fetchall()
    assert groups == [("warmth",), ("courage",)]


def test_rule_crisis_never_calls_ai_even_without_budget(db, run):
    db.execute(f"insert into usage_daily values ({engine.limits.TODAY}, 5000)")
    ai = FakeAI()
    assert isinstance(run(ai, "이제 다 죽고싶어"), Crisis)
    assert ai.prompts == []


def test_ai_risk_is_crisis(db, run):
    assert isinstance(run(FakeAI(risk=True, ambiguous=True)), Crisis)
    assert count(db) == 0


def test_asks_back_only_once(db, run):
    assert isinstance(run(FakeAI(ambiguous=True)), AskBack)
    assert isinstance(run(FakeAI(picks(1, 2), ambiguous=True), answer="skip"), Prescribed)


def test_answer_decides_group(db, run):
    run(FakeAI(picks(1, 2)), answer="wisdom")
    assert db.execute('select "group" from prescriptions').fetchone() == ("wisdom",)


def test_unknown_books_are_dropped(db, run):
    assert isinstance(run(FakeAI(picks(1, 99), picks(0, 1, 3, 99))), Prescribed)
    assert count(db, "prescription_items") == 2


def test_one_good_book_is_enough_after_retry(db, run):
    assert isinstance(run(FakeAI(picks(1), picks(1))), Prescribed)
    assert count(db, "prescription_items") == 1


def test_missing_needed_group_is_error_and_keeps_reservation(db, run):
    with pytest.raises(llm.LLMError):
        run(FakeAI(picks(2, 3), picks(99)))
    assert count(db) == 0
    assert db.execute("select cost_krw from usage_daily").fetchone()[0] == engine.RESERVE_KRW


def test_inactive_book_is_never_a_candidate(db, run):
    db.execute("update books set active = false where title = '책 wisdom'")
    ai = FakeAI(picks(1, 2))
    run(ai)
    assert "책 wisdom" not in ai.prompts[-1] and "책 warmth" in ai.prompts[-1]


def test_limits(db, run):
    db.execute(f"insert into usage_daily values ({engine.limits.TODAY}, 4990)")
    assert isinstance(run(FakeAI()), LimitReached)


def test_raw_text_not_stored(db, run):
    run(FakeAI(picks(1, 2)))
    for table in ("prescriptions", "prescription_items", "usage_daily", "visits_daily"):
        assert "비밀단어" not in str(db.execute(f"select * from {table}").fetchall())
