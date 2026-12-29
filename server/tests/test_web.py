import html
import re
from pathlib import Path

import pytest
from app.main import app
from app.symptoms import GROUPS, SHELF, SYMPTOMS, Book, swap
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


def test_shelf_is_complete_and_books_never_repeat():
    assert len(SYMPTOMS) == len({s.slug for s in SYMPTOMS}) == len(SHELF) == 20
    isbns = [book.isbn for books in SHELF.values() for book in books]
    assert len(isbns) == len(set(isbns)) and all(re.fullmatch(r"97[89]\d{10}", isbn) for isbn in isbns)
    for s in SYMPTOMS:
        assert s.group in GROUPS and len(SHELF[s.slug]) >= 4, s.slug
        for book in SHELF[s.slug]:
            assert all(book), book
            assert (STATIC / f"img/book-{book.cover}.png").exists(), book


@pytest.mark.parametrize("s", SYMPTOMS, ids=lambda s: s.slug)
def test_every_book_opens(s):
    for book in SHELF[s.slug]:
        text = html.unescape(client.get(f"/symptoms/{s.slug}?book={book.isbn}").text)
        words = (s.name, book.title, book.why, book.dose, book.side, GROUPS[s.group].name)
        for expected in (*words, f"book-{book.cover}.png"):
            assert expected in text


def test_unknown_book_shows_first_one():
    assert SHELF["two-am"][0].title in client.get("/symptoms/two-am?book=<script>").text


def test_same_potion_gives_different_books():
    found = {re.search(r"book=(\d+)", client.get("/symptoms/two-am/brew").text).group(1) for _ in range(40)}
    assert len(found) > 1


def test_swap_reaches_every_book_and_follows_weight():
    books = [Book(str(n), "", "", "", "", "", weight, "") for n, weight in enumerate((3, 5, 1))]
    seen, book = [], books[0]
    for _ in books:
        seen.append(book)
        book = swap(books, book, "read")
    assert seen == books
    assert swap(books, books[0], "heavy") == books[2] and swap(books, books[0], "light") == books[1]
    assert swap(books, books[1], "light") == books[2]  # 더 묵직한 책이 없으면 그냥 다음 책
    assert swap(books[:1], books[0], "read") == books[0]


def shelf(path):
    return re.findall(r'href="/symptoms/([a-z-]+)/brew"', client.get(path).text)


def test_shelves_show_everything_before_repeating():
    path, seen = "/", []
    for _ in range(3):
        page = client.get(path).text
        seen += re.findall(r'href="/symptoms/([a-z-]+)/brew"', page)
        path = re.search(r'href="(/\?seen=[^"]+)"', page).group(1)
    assert len(seen) == len(set(seen)) == 18
    page = client.get(path).text  # 마지막에는 남은 2개와 이미 본 4개
    last = re.findall(r'href="/symptoms/([a-z-]+)/brew"', page)
    assert set(last) | set(seen) == {s.slug for s in SYMPTOMS} and len(last) == 6
    path = re.search(r'href="(/\?seen=[^"]+)"', page).group(1)
    assert len(shelf(path)) == 6 and path.count(",") == 19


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
    assert 'data-url="http://testserver/symptoms/two-am?book=9791161571188&amp;from=share"' in text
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


def test_gift_hides_the_symptom():
    s, book = SYMPTOMS[0], SHELF[SYMPTOMS[0].slug][1]
    text = html.unescape(client.get(f"/gift/{s.slug}?book={book.isbn}").text)
    assert book.title in text and s.name not in text and "og-gift.png" in text


def test_about_opens_without_worry_page():
    text = client.get("/about").text
    assert "개인정보 안내" in text and "Gemini" not in text


def test_cat_faces_match_the_picture():
    """표정 이름의 수와 그림의 칸 수가 다르면 엉뚱한 얼굴이 나온다."""
    script = (STATIC / "cat.js").read_text(encoding="utf-8")
    for name, cell, pictures in (("POSES", 48, ["cat-cabinet", "cat-brew"]), ("CALM", 34, ["aegi-shelf", "aegi-desk", "aegi-floor"])):
        count = re.search(rf"const {name} = \[(.*?)\]", script)[1].count(",") + 1
        for picture in pictures:
            width = int.from_bytes((STATIC / f"img/{picture}.png").read_bytes()[16:20], "big")
            assert width == count * cell, picture
