import json

import build_profiles as bp
import pytest

BOOKS = [{"isbn13": str(i), "title": f"책{i}", "author": "나", "kdc": "813", "description": "글"} for i in range(5)]
PROFILE = bp.Profile(group="none", states=[], needs=[], audience="누구나", weight=1, difficulty=1, cautions=[])


@pytest.fixture
def files(tmp_path, monkeypatch):
    monkeypatch.setattr(bp, "BOOKS", tmp_path / "books.json")
    monkeypatch.setattr(bp, "KPIPA", tmp_path / "books_kpipa.json")
    monkeypatch.setattr(bp, "EXCLUDED", tmp_path / "excluded.json")
    monkeypatch.setattr(bp, "OUT", tmp_path / "profiles.jsonl")
    monkeypatch.setattr(bp, "PAUSE", 0)
    bp.BOOKS.write_text(json.dumps(BOOKS), encoding="utf-8")


def test_resumes_after_quota(files, monkeypatch):
    asked = []

    def fake(client, system, user, schema):
        if len(asked) == 2:
            raise bp.llm.QuotaError("한도")
        asked.append(user)
        return PROFILE, 0.0

    monkeypatch.setattr(bp.llm, "complete_json", fake)
    bp.run(None)
    assert len(bp.read_done()) == 2
    monkeypatch.setattr(bp.llm, "complete_json", lambda *args: (PROFILE, 0.0))
    bp.run(None)
    assert sorted(row["isbn13"] for row in bp.read_done()) == ["0", "1", "2", "3", "4"]


def test_old_version_is_made_again(files):
    bp.OUT.write_text(json.dumps({"isbn13": "0", "version": "old"}) + "\n", encoding="utf-8")
    assert len(bp.pending(BOOKS, bp.read_done())) == 5


def test_books_from_both_sources_without_excluded(files):
    bp.KPIPA.write_text(json.dumps([{**BOOKS[0], "title": "겹친 책"}, {**BOOKS[0], "isbn13": "9"}]), encoding="utf-8")
    bp.EXCLUDED.write_text(json.dumps({"0": "dated", "1": "child", "2": ""}), encoding="utf-8")
    books = {book["isbn13"]: book["title"] for book in bp.read_books()}
    assert set(books) == {"0", "2", "3", "4", "9"} and books["0"] == "책0"
    assert len(bp.read_books(everything=True)) == 6
