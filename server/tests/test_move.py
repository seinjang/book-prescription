"""새 주소로 이사할 때 서재, 로그인, 공유 링크가 끊기지 않는지 본다."""

import time

import pytest
from app import session
from app.main import app
from app.symptoms import SHELF
from fastapi.testclient import TestClient
from test_login import enter, kakao  # noqa: F401
from test_rx import ai, me, send  # noqa: F401

BOOK = SHELF["two-am"][0]
NEW = {"x-forwarded-host": "new.example"}


@pytest.fixture
def moved(monkeypatch):
    monkeypatch.setenv("BP_ORIGIN", "https://new.example/")


def test_only_one_cookie_reaches_the_server(kakao, me):  # noqa: F811
    me.post(f"/v1/my/{BOOK.isbn}")
    enter(me)
    assert set(me.cookies) == {"__session"} and BOOK.title in me.get("/my").text


def test_old_cookie_still_opens_the_shelf(me, db):  # noqa: F811
    db.execute("truncate my_books")
    old = TestClient(app, cookies={"bp_owner": "old-token"})
    kept = old.post(f"/v1/my/{BOOK.isbn}").headers.get_list("set-cookie")
    assert any(c.startswith('bp_owner=""') and "Max-Age=0" in c for c in kept) and old.cookies["__session"].startswith("old-token~")
    assert BOOK.title in old.get("/my").text


def test_abandoned_goodbye_does_not_break_the_next_login(kakao, me, monkeypatch):  # noqa: F811
    enter(me)
    me.delete("/v1/me")  # 카카오까지 다녀오지 않고 창을 닫았다
    later = time.time() + session.LOGIN_SECONDS + 1
    monkeypatch.setattr(session.time, "time", lambda: later)
    assert enter(me).headers["location"] == "/my?login=done" and "/v1/user/unlink" not in kakao.calls


@pytest.mark.parametrize("value", ["", "~", "a~b", "a~b~글자~1", "a~b~²~1", "~~~~~~"])
def test_broken_cookie_is_ignored(me, value):  # noqa: F811
    assert TestClient(app).get("/my", headers={"cookie": f"__session={value}".encode()}).status_code == 200


def test_old_address_sends_pages_to_the_new_one(moved, me):  # noqa: F811
    answer = me.get("/symptoms/two-am?book=1&from=share", follow_redirects=False)
    assert answer.status_code == 307 and answer.headers["location"] == "https://new.example/symptoms/two-am?book=1&from=share"
    assert me.get("/status").json()["status"] == "ok" and me.get("/static/style.css", follow_redirects=False).status_code == 200
    assert me.post(f"/v1/my/{BOOK.isbn}", follow_redirects=False).status_code == 200


def test_links_and_login_use_the_new_address(moved, kakao):  # noqa: F811
    front = TestClient(app, headers=NEW)
    page = front.get("/symptoms/two-am", follow_redirects=False)
    assert page.status_code == 200 and "https://new.example/symptoms/two-am" in page.text and "testserver" not in page.text
    login = front.get("/login/kakao", follow_redirects=False)
    assert "redirect_uri=https%3A%2F%2Fnew.example%2Flogin%2Fkakao%2Fback" in login.headers["location"]
    assert "Secure" in login.headers["set-cookie"]


def test_missing_page_is_never_stored_in_front(me):  # noqa: F811
    for path in ("/none", "/p/not-an-id"):
        answer = me.get(path)
        assert answer.status_code == 404 and answer.headers["cache-control"] == "no-store"
