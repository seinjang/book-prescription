from uuid import uuid4

import pytest
from app import engine, llm
from app.engine import AskBack, Busy, Crisis, LimitReached, Prescribed
from fakes import FakeAI, picks

WORRY = "비밀단어 회사에 다니는데 요즘 너무 지쳤어"



@pytest.fixture
def run(db, books, monkeypatch):
    def call(ai, text=WORRY, answer="", owner="owner", request_id=None):
        monkeypatch.setattr(llm, "complete_json", ai.complete_json)
        monkeypatch.setattr(llm, "embed", ai.embed)
        return engine.prescribe(db, None, text, answer, owner, request_id or uuid4())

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


def test_same_request_is_made_once(db, run):
    request_id, ai = uuid4(), FakeAI(picks(1, 2))
    first = run(ai, request_id=request_id)
    assert run(ai, request_id=request_id) == first and len(ai.prompts) == 2
    assert isinstance(run(ai, owner="other", request_id=request_id), Busy)


@pytest.fixture
def item(db, run):
    """온기 책을 받은 처방전. 온기에는 바꿔 줄 책이 네 권 더 있다."""
    for n in range(4):
        db.execute(
            """insert into books (isbn13, title, author, kdc, active, "group", profile, profile_text, embedding)
            select %s, %s, author, kdc, true, "group", profile, '', embedding from books where title = '책 warmth'""",
            (f"new{n}", f"새 책 {n}"),
        )
    run(FakeAI(picks(1, 13)))
    return db.execute("select id from prescription_items order by id").fetchone()[0]


def test_replace_never_repeats_and_stops_after_three(db, item):
    titles = []
    for _ in range(4):
        row = db.execute("select title from prescription_items i join books b on b.id = book_id where i.id = %s", (item,)).fetchone()
        titles.append(row[0])
        done = engine.replace_item(db, None, item, "heavy", "owner")
    assert done is False and len(set(titles)) == 4


def test_failed_replace_gives_the_chance_back(db, item, monkeypatch):
    monkeypatch.setattr(llm, "complete_json", FakeAI(picks(99)).complete_json)
    with pytest.raises(llm.LLMError):
        engine.replace_item(db, None, item, "read", "owner")
    assert db.execute("select seen from prescriptions").fetchone()[0] == []


def test_only_owner_can_replace(db, item):
    assert engine.replace_item(db, None, item, "read", "other") is None
