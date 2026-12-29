from datetime import date

import fetch_books as fb
import pytest
from check_sources import SourceError

BOOK = {"isbn13": "9788900000001", "title": "가", "author": "나", "kdc": "863-17-49=2", "description": "다" * 100}


@pytest.mark.parametrize("raw, expected", [("863-17-49=2", "863"), ("813.7-20-1", "813.7"), ("아동 808.9", "808.9"), ("미정", "")])
def test_kdc(raw, expected):
    assert fb.kdc(raw) == expected


def test_choose_drops_duplicates_and_unusable():
    short = {**BOOK, "isbn13": "9788900000002", "description": "짧음"}
    assert fb.choose([BOOK, BOOK, short]) == [{**BOOK, "kdc": "863"}]


def test_reads_every_page(monkeypatch):
    starts = []

    def fake(xml):
        return 150, [BOOK] * (100 if starts[-1] == 1 else 50)

    monkeypatch.setattr(fb, "fetch", lambda url, params: starts.append(params["startRowNumApi"]))
    monkeypatch.setattr(fb, "parse_picks", fake)
    assert len(fb.fetch_category("key", "11", date(2026, 12, 29))) == 150
    assert starts == [1, 101]


def test_missing_page_is_error(monkeypatch):
    monkeypatch.setattr(fb, "fetch", lambda url, params: "")
    monkeypatch.setattr(fb, "parse_picks", lambda xml: (150, []))
    with pytest.raises(SourceError):
        fb.fetch_category("key", "11", date(2026, 12, 29))
