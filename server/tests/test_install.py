"""홈 화면에 설치하는 데 필요한 파일과, 기기에 개인 화면을 담지 않는지 본다."""

import json
import re

from app.main import app
from app.symptoms import SHELF
from fastapi.testclient import TestClient
from test_rx import ai, me, send  # noqa: F401

client = TestClient(app)
CARD = 'id="install"'


def test_app_file_and_icons_open():
    page = client.get("/").text
    path = re.search(r'rel="manifest" href="(?:http://testserver)?([^"]+)"', page).group(1)
    app_file = json.loads(client.get(path).text)
    assert app_file["id"] == app_file["scope"] == "/" and app_file["display"] == "standalone"
    assert client.get(app_file["start_url"]).status_code == 200
    for icon in app_file["icons"]:
        image = client.get(icon["src"])
        assert image.status_code == 200
        wide, high = (int.from_bytes(image.content[at : at + 4], "big") for at in (16, 20))  # PNG에 적힌 크기
        assert f"{wide}x{high}" == icon["sizes"]


def test_offline_keeps_only_public_files(me):  # noqa: F811
    worker = me.get("/sw.js")
    assert "javascript" in worker.headers["content-type"] and worker.headers["cache-control"] == "no-cache"
    kept = set(re.findall(r'"(/[^"]+)"', worker.text))
    assert kept == {"/static/offline.html", "/static/img/offline.png", "/static/fonts/Galmuri11-Bold.woff2", "/static/help.css", "/help"}
    for path in kept | set(re.findall(r'(?:src=|url\()"?(/[^")]+)', me.get("/static/offline.html").text)):
        assert me.get(path).status_code == 200, path


def test_only_the_owner_is_asked_to_install(me):  # noqa: F811
    url = send(me).json()["url"]
    assert CARD in me.get(url).text
    me.post(f"/v1/prescriptions/{url.rsplit('/', 1)[-1]}/share")
    other = TestClient(app)
    assert other.get(url).status_code == 200 and CARD not in other.get(url).text
    book = SHELF["two-am"][0].isbn
    assert CARD in client.get("/symptoms/two-am").text
    for path in (f"/symptoms/two-am?book={book}&from=share", f"/gift/two-am?book={book}", "/", "/help"):
        assert CARD not in client.get(path).text, path


def test_crisis_page_has_no_app_parts(me):  # noqa: F811
    page = me.get("/help").text
    assert "manifest" not in page and "serviceWorker" not in page and "<img" not in page
