from urllib.parse import parse_qs, urlsplit

import httpx
import pytest
from app import login, session
from app.main import app
from app.symptoms import SHELF
from fastapi.testclient import TestClient
from test_rx import ai, me, send  # noqa: F401

FIRST, SECOND = SHELF["two-am"][:2]


@pytest.fixture
def kakao(me, db, monkeypatch):  # noqa: F811
    """가짜 카카오. who로 로그인할 사람을 바꾸고 calls로 부른 주소를 본다."""
    db.execute("truncate my_books")
    for name in ("BP_KAKAO_KEY", "BP_KAKAO_SECRET", "BP_LOGIN_SECRET"):
        monkeypatch.setenv(name, f"secret-{name}")

    class Kakao:
        who, calls, down = 1001, [], False

        def handle(self, request):
            self.calls.append(request.url.path)
            if self.down:
                return httpx.Response(500)
            return httpx.Response(200, json={"access_token": "t"} if request.url.path == "/oauth/token" else {"id": self.who})

    fake, real = Kakao(), httpx.Client
    fake.calls = []
    monkeypatch.setattr(login.httpx, "Client", lambda **_: real(transport=httpx.MockTransport(fake.handle)))
    return fake


def enter(client, **change):
    there = client.get("/login/kakao", follow_redirects=False).headers["location"]
    query = {key: value[0] for key, value in parse_qs(urlsplit(there).query).items()}
    assert there.startswith("https://kauth.kakao.com/oauth/authorize?") and query["redirect_uri"] == "http://testserver/login/kakao/back"
    return client.get("/login/kakao/back", params={"code": "c", "state": query["state"], **change}, follow_redirects=False)


def owner(client):
    return client.cookies[session.NAME].split("~")[0]


def test_closed_without_keys(me):  # noqa: F811
    assert me.get("/login/kakao").status_code == 404 and "카카오" not in me.get("/my").text


def test_same_shelf_on_another_device(kakao, me):  # noqa: F811
    me.post(f"/v1/my/{FIRST.isbn}")
    url = send(me).json()["url"]
    assert enter(me).headers["location"] == "/my?login=done"
    other = TestClient(app)
    other.put(f"/v1/my/{FIRST.isbn}", json={"state": "done", "stars": 5, "note": "좋다"})
    other.post(f"/v1/my/{SECOND.isbn}")
    enter(other)
    for client in (me, other):
        page = client.get("/my").text
        assert "다 읽은 책 <b>1권" in page and "읽고 싶은 책 <b>1권" in page and "로그아웃" in page
        assert client.get(url).status_code == 200


def test_login_does_not_reset_the_daily_count(kakao, me, db):  # noqa: F811
    send(me)
    enter(me)
    other = TestClient(app)
    send(other)
    enter(other)
    assert db.execute("select count from visits_daily").fetchall() == [(2,)]


def test_other_people_and_logout(kakao, me):  # noqa: F811
    me.post(f"/v1/my/{FIRST.isbn}")
    enter(me)
    kakao.who = 1002
    enter(me)  # 같은 브라우저에서 다른 계정으로 로그인해도 앞사람의 책을 가져오지 않는다
    assert FIRST.title not in me.get("/my").text
    kakao.who = 1001
    enter(me)
    assert FIRST.title in me.get("/my").text
    me.post("/logout")
    assert session.NAME not in me.cookies and FIRST.title not in me.get("/my").text


@pytest.mark.parametrize("change", [{"state": "남이 만든 값"}, {"state": ""}, {"code": ""}])
def test_forged_or_cancelled_login_changes_nothing(kakao, me, change):  # noqa: F811
    me.post(f"/v1/my/{FIRST.isbn}")
    before = owner(me)
    assert enter(me, **change).headers["location"] == "/my?login=failed"
    assert owner(me) == before and kakao.calls == []


def test_kakao_failure_keeps_the_shelf(kakao, me, caplog):  # noqa: F811
    me.post(f"/v1/my/{FIRST.isbn}")
    kakao.down = True
    assert enter(me).headers["location"] == "/my?login=failed"
    page = me.get("/my?login=failed").text
    assert FIRST.title in page and "로그인하지 못했다냥" in page and "secret-" not in caplog.text


def test_forget_also_unlinks_kakao(kakao, me, db):  # noqa: F811
    me.post(f"/v1/my/{FIRST.isbn}")
    enter(me)
    assert 'data-next="/login/kakao"' in me.get("/my").text
    assert me.delete("/v1/me").status_code == 204
    assert enter(me).headers["location"] == "/"
    assert kakao.calls[-1] == "/v1/user/unlink" and session.NAME not in me.cookies
    assert db.execute("select count(*) from my_books").fetchone() == (0,)


def app_enter(phone, **change):
    """앱에서 시작해 브라우저로 카카오에 다녀온다. 앱으로 돌아온 주소의 값을 준다."""
    there = phone.post("/v1/login/kakao/start").json()["url"]
    query = {key: value[0] for key, value in parse_qs(urlsplit(there).query).items()}
    assert there.startswith("https://kauth.kakao.com/oauth/authorize?") and query["redirect_uri"] == "http://testserver/login/kakao/back"
    params = {"code": "c", "state": query["state"], **change}
    back = TestClient(app).get("/login/kakao/back", params=params, follow_redirects=False)
    assert back.headers["location"].startswith("bookrx://login?") and "set-cookie" not in back.headers
    return {key: value[0] for key, value in parse_qs(urlsplit(back.headers["location"]).query).items()}


def test_app_and_web_share_the_shelf(kakao, me):  # noqa: F811
    web = TestClient(app)
    web.post(f"/v1/my/{FIRST.isbn}")
    enter(web)
    me.post(f"/v1/my/{SECOND.isbn}")
    assert me.get("/v1/my").json()["linked"] is False
    ticket = app_enter(me)["ticket"]
    assert owner(web) not in ticket and owner(web)[2:] not in ticket  # 주소에 쿠키 값이 드러나지 않는다
    assert me.post("/v1/login/kakao", json={"ticket": ticket}).json() == {"status": "ready"}
    shelf = me.get("/v1/my").json()
    assert owner(me) == owner(web) and shelf["linked"] is True
    assert {book["isbn"] for book in shelf["want"]} == {FIRST.isbn, SECOND.isbn}
    assert me.post("/v1/login/kakao", json={"ticket": ticket}).status_code == 400  # 한 번 쓴 표는 다시 못 쓴다


def test_ticket_works_only_on_the_phone_that_asked(kakao, me, monkeypatch):  # noqa: F811
    me.post(f"/v1/my/{FIRST.isbn}")
    ticket = app_enter(me)["ticket"]
    thief = TestClient(app)
    assert thief.post("/v1/login/kakao", json={"ticket": ticket}).status_code == 400
    thief.post("/v1/login/kakao/start")
    assert thief.post("/v1/login/kakao", json={"ticket": ticket}).status_code == 400
    head, body, tag = ticket.rsplit(".", 2)
    for bad in ("", "a", "...", "가.나.다.라", f"{head}.{body[:-1]}{'0' if body[-1] != '0' else '1'}.{tag}", f"{head}9.{body}.{tag}"):
        assert me.post("/v1/login/kakao", json={"ticket": bad}).status_code == 400
    now = login.time.time()
    monkeypatch.setattr(login.time, "time", lambda: now + 121)
    assert me.post("/v1/login/kakao", json={"ticket": ticket}).status_code == 400
    monkeypatch.setattr(login.time, "time", lambda: now)
    assert me.post("/v1/login/kakao", json={"ticket": ticket}).status_code == 200


def test_app_login_cancelled_or_broken_keeps_the_shelf(kakao, me):  # noqa: F811
    me.post(f"/v1/my/{FIRST.isbn}")
    assert app_enter(me, code="") == {"failed": "1"} and kakao.calls == []
    kakao.down = True
    assert app_enter(me) == {"failed": "1"}
    assert [book["isbn"] for book in me.get("/v1/my").json()["want"]] == [FIRST.isbn]


def test_app_forget_unlinks_and_can_start_again(kakao, me):  # noqa: F811
    me.post("/v1/login/kakao", json={"ticket": app_enter(me)["ticket"]})
    me.delete("/v1/me")
    assert app_enter(me) == {"left": "1"} and kakao.calls[-1] == "/v1/user/unlink"
    me.post("/logout")
    assert "ticket" in app_enter(me)
