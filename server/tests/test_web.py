import re
from pathlib import Path

import pytest
from app.main import app
from app.symptoms import GROUPS, SYMPTOMS
from fastapi.testclient import TestClient

client = TestClient(app)
STATIC = Path(__file__).parents[1] / "app/static"
PAGES = ["/"] + [f"/symptoms/{s.slug}{tail}" for s in SYMPTOMS for tail in ("", "/brew")]


@pytest.mark.parametrize("path", PAGES)
def test_page_opens_with_every_file_it_uses(path):
    page = client.get(path)
    assert page.status_code == 200
    for url in set(re.findall(r'(?:src|href|content)="(?:http://testserver)?(/static/[^"]+)"', page.text)):
        assert client.get(url).status_code == 200, url


@pytest.mark.parametrize("path", PAGES)
def test_no_affiliation_words(path):
    assert not re.search("길드|크루", client.get(path).text)


def test_symptoms_are_complete_and_books_never_repeat():
    assert len(SYMPTOMS) == len({s.slug for s in SYMPTOMS}) == 10
    books = [title for s in SYMPTOMS for title in (s.title, s.also_title)]
    assert len(set(books)) == 20
    for s in SYMPTOMS:
        assert all(s)
        assert {s.group, s.also_group} <= set(GROUPS)
        assert s.group != s.also_group


@pytest.mark.parametrize("s", SYMPTOMS, ids=lambda s: s.slug)
def test_prescription_shows_book_and_help(s):
    text = client.get(f"/symptoms/{s.slug}").text
    for expected in (s.name, s.title, s.dose, s.side, s.also_title, GROUPS[s.group].name, 'href="tel:109"'):
        assert expected in text


def shelf(path):
    return re.findall(r'href="/symptoms/([a-z-]+)/brew"', client.get(path).text)


def test_shelf_shows_six_and_next_shelf_starts_with_unseen():
    everything = {s.slug for s in SYMPTOMS}
    for _ in range(50):
        first = shelf("/")
        assert len(set(first)) == len(first) == 6
        link = re.search(r'href="(/\?seen=[^"]+)"', client.get("/?seen=" + ",".join(first)).text)
        second = shelf("/?seen=" + ",".join(first))
        assert len(set(second)) == 6
        assert everything - set(first) <= set(second)
        assert link


def test_shelf_ignores_unknown_seen():
    page = client.get("/?seen=none,<script>")
    assert page.status_code == 200
    assert "none,<script>" not in page.text
    assert len(shelf("/?seen=none,<script>")) == 6


def test_shared_visitor_is_invited_to_pick():
    assert "나도 골라 보기" in client.get("/symptoms/two-am?from=share").text
    assert "나도 골라 보기" not in client.get("/symptoms/two-am").text


def test_share_link_and_preview_are_absolute():
    text = client.get("/symptoms/two-am").text
    assert 'data-url="http://testserver/symptoms/two-am?from=share"' in text
    assert 'property="og:image" content="http://testserver/static/img/og-two-am.png"' in text


@pytest.mark.parametrize(
    "method, path",
    [("GET", "/symptoms/none"), ("GET", "/symptoms/none/brew"), ("POST", "/symptoms/none/share"), ("GET", "/nope")],
)
def test_unknown_address_is_404(method, path):
    response = client.request(method, path)
    assert response.status_code == 404
    assert "그런 물약은 없다냥" in response.text


def test_events_log_symptom_but_not_visitor(caplog):
    caplog.set_level("INFO", logger="cabinet")
    client.get("/symptoms/two-am?from=share&name=secret", headers={"X-Forwarded-For": "203.0.113.9"})
    assert client.post("/symptoms/two-am/share").status_code == 204
    messages = [r.getMessage() for r in caplog.records if r.name == "cabinet"]
    assert messages == ["view two-am share", "share two-am"]


def test_wrong_method_is_405():
    assert client.post("/").status_code == 405


def test_every_ingredient_has_a_picture():
    rows = re.findall(r'^  \[".+", [0-4], ".+"\],$', (STATIC / "brew.js").read_text(encoding="utf-8"), re.M)
    assert len(rows) == 22
    assert all((STATIC / f"img/ing{i}.png").exists() for i in range(22))
