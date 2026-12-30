import pytest
from app import mybooks, session
from app.main import app
from app.symptoms import SHELF
from fastapi.testclient import TestClient
from test_rx import ai, me, send  # noqa: F401

CABINET = SHELF["two-am"][0]


@pytest.fixture(autouse=True)
def empty(db):
    db.execute("truncate my_books")


@pytest.mark.parametrize(
    "groups, title",
    [
        ([], "견습 서재지기"),
        (["warmth"] * 4, "견습 서재지기"),
        (["warmth"] * 5, "이불 속 이야기꾼"),
        (["wisdom", "warmth", "warmth", "wisdom", "courage"], "따뜻한 탐구자"),  # 같은 권수면 최근에 읽은 지혜가 앞
        (["courage"] * 3 + ["adventure"] * 2, "일단 떠나는 모험가"),
    ],
)
def test_reader_title(groups, title):
    assert mybooks.reader_title(groups) == title


def test_every_pair_has_a_title():
    names = ("warmth", "wisdom", "adventure", "courage")
    assert set(mybooks.TITLES) == {(a, b) for a in names for b in (*names, "") if a != b}


def test_keep_read_and_take_back(me):  # noqa: F811
    isbn = CABINET.isbn
    assert me.post(f"/v1/my/{isbn}").status_code == 200
    page = me.get("/my").text
    assert CABINET.title in page and "읽고 싶은 책 <b>1권" in page
    assert me.put(f"/v1/my/{isbn}", json={"state": "done", "stars": 4, "note": "<b>좋았다</b>"}).status_code == 200
    page = me.get("/my").text
    assert "다 읽은 책 <b>1권" in page and "&lt;b&gt;좋았다" in page and "<b>좋았다" not in page
    me.post(f"/v1/my/{isbn}")  # 처방전에서 다시 눌러도 읽은 기록이 남아야 한다
    assert "다 읽은 책 <b>1권" in me.get("/my").text
    assert me.delete(f"/v1/my/{isbn}").status_code == 204
    assert CABINET.title not in me.get("/my").text


def test_app_reads_the_same_shelf(me):  # noqa: F811
    url = send(me).json()["url"]
    first, second = (book.isbn for book in SHELF["two-am"][:2])
    me.post(f"/v1/my/{first}")
    me.put(f"/v1/my/{second}", json={"state": "done", "stars": 3, "note": "좋았다"})
    answer = me.get("/v1/my")
    shelf = answer.json()
    assert answer.headers["Cache-Control"] == "private, no-store"
    assert [b["isbn"] for b in shelf["want"]] == [first] and shelf["want"][0]["cover"] == CABINET.cover
    assert [(b["isbn"], b["stars"], b["note"]) for b in shelf["done"]] == [(second, 3, "좋았다")]
    assert (shelf["title"], shelf["left"]) == ("견습 서재지기", 4)
    assert [(p["id"], p["symptom"]) for p in shelf["prescriptions"]] == [(url[3:], "만성 방전")]
    empty = TestClient(app).get("/v1/my").json()
    assert empty["want"] == empty["done"] == empty["prescriptions"] == []


def test_only_mine(me):  # noqa: F811
    me.post(f"/v1/my/{CABINET.isbn}")
    other = TestClient(app)
    assert CABINET.title not in other.get("/my").text
    other.delete(f"/v1/my/{CABINET.isbn}")
    assert CABINET.title in me.get("/my").text


@pytest.mark.parametrize("body", [{"state": "lost"}, {"stars": 6}, {"stars": -1}, {"note": "가" * 101}])
def test_bad_values(me, body):  # noqa: F811
    assert me.put(f"/v1/my/{CABINET.isbn}", json=body).status_code == 422


def test_unknown_book_and_full_shelf(me, monkeypatch):  # noqa: F811
    assert me.post("/v1/my/9999999999999").status_code == 404
    monkeypatch.setattr(mybooks, "MOST", 1)
    assert me.post(f"/v1/my/{CABINET.isbn}").status_code == 200
    assert me.post(f"/v1/my/{SHELF['two-am'][1].isbn}").status_code == 409
    assert me.put(f"/v1/my/{CABINET.isbn}", json={"state": "done"}).status_code == 200


def test_forget_everything(me, db):  # noqa: F811
    url = send(me).json()["url"]
    me.post(f"/v1/my/{CABINET.isbn}")
    assert me.delete("/v1/me").status_code == 204
    assert db.execute("select (select count(*) from my_books) + (select count(*) from prescriptions)").fetchone() == (0,)
    assert me.get(url).status_code == 404 and session.NAME not in me.cookies


def test_old_records_are_cleaned(me, db):  # noqa: F811
    send(me)
    db.execute("update prescriptions set created_at = now() - interval '13 months'")
    send(me)
    assert db.execute("select count(*) from prescriptions").fetchone() == (1,)


def test_visitor_without_cookie_owns_nothing(me):  # noqa: F811
    assert "읽고 싶은 책 <b>0권" in TestClient(app).get("/my").text
