import re
from uuid import uuid4

import httpx
import pytest
from app import engine, libraries, llm, rx
from app.main import app
from fakes import FakeAI, picks
from fastapi.testclient import TestClient

WORRY = "비밀단어 회사에 다니는데 요즘 너무 지쳤어"


@pytest.fixture
def ai(db, books, database_url, monkeypatch):
    keys = {"DATABASE_URL": database_url, "BP_GEMINI_PAID_KEY": "test-key", "BP_DATA4LIBRARY_KEY": "library-key"}
    for name, value in keys.items():
        monkeypatch.setenv(name, value)

    def use(fake):
        monkeypatch.setattr(llm, "complete_json", fake.complete_json)
        monkeypatch.setattr(llm, "embed", fake.embed)
        return fake

    use(FakeAI(picks(1, 2)))
    return use


@pytest.fixture
def me(ai):
    return TestClient(app)


def send(client, text=WORRY, **more):
    return client.post("/v1/prescriptions", json={"text": text, "request_id": str(uuid4()), "adult": True, **more})


def test_closed_without_keys(monkeypatch):
    monkeypatch.delenv("BP_GEMINI_PAID_KEY", raising=False)
    assert TestClient(app).get("/worry").status_code == 404
    assert "내 고민 직접 쓰기" not in TestClient(app).get("/").text


def test_quoted_database_url_still_opens(me, database_url, monkeypatch):
    monkeypatch.setenv("DATABASE_URL", f"'{database_url}'\n")
    assert me.get("/my").status_code == 200


def test_pages_open_with_every_file(me):
    assert "내 고민 직접 쓰기" in me.get("/").text
    for path in ("/worry", "/help", send(me).json()["url"]):
        page = me.get(path)
        assert page.status_code == 200 and not re.search("길드|크루", page.text)
        for url in set(re.findall(r'(?:src|href|content)="(?:http://testserver)?(/static/[^"]+)"', page.text)):
            assert me.get(url).status_code == 200, url


@pytest.mark.parametrize("text, status", [(" " * 20, 422), ("가" * 9, 422), ("가" * 10, 200), ("가" * 500, 200), ("가" * 501, 422)])
def test_length_limits(me, text, status):
    response = send(me, text)
    assert response.status_code == status
    assert "가가가" not in response.text


def test_only_mine_until_shared(me):
    url = send(me).json()["url"]
    other = TestClient(app)
    mine = me.get(url)
    assert mine.headers["X-Robots-Tag"] == "noindex" and "지친 마음" in mine.text and "이유" in mine.text
    assert other.get(url).status_code == 404
    link = f"/v1/prescriptions/{url[3:]}/share"
    assert other.post(link).status_code == 404 and me.post(link).status_code == 204
    shared = other.get(url)
    assert "만성 방전" in shared.text and "지친 마음" not in shared.text and "<p>이유</p>" not in shared.text
    assert me.delete(link).status_code == 204 and other.get(url).status_code == 404


def test_ai_is_only_for_adults_but_help_is_for_everyone(me, db, monkeypatch):
    monkeypatch.setattr(engine, "prescribe", lambda *_: pytest.fail("18세 미만의 글을 AI로 보냈다"))
    body = {"text": WORRY, "request_id": str(uuid4())}
    answer = me.post("/v1/prescriptions", json=body)
    assert answer.json() == {"status": "age"} and "set-cookie" not in answer.headers
    assert send(me, adult=False).json() == {"status": "age"}
    assert send(me, "요즘 자꾸 죽고 싶다는 생각이 들어요", adult=False).json() == {"status": "crisis"}


def test_privacy_page_names_who_gets_the_data(me):
    web, phone = me.get("/about").text, me.get("/about?app=1").text
    for text in (web, phone):
        assert all(word in text for word in ("Gemini API", "Neon", "만 18세부터", "앱의 알림", "내 기록 모두 지우기", "부터 적용해요"))
    assert 'href="http://testserver/my"' in web or 'href="/my"' in web
    assert '/my"' not in phone and "물약 찬장으로 가기" not in phone  # 앱 안의 창에서는 웹의 빈 약봉투로 보내지 않는다


def test_app_reads_only_my_prescription(me):
    id = send(me).json()["url"][3:]
    link = f"/v1/prescriptions/{id}"
    mine = me.get(link)
    assert mine.headers["Cache-Control"] == "private, no-store"
    rx = mine.json()
    assert (rx["id"], rx["symptom"], rx["summary"], rx["shared"], rx["left"]) == (id, "만성 방전", "지친 마음", False, 3)
    assert {"id", "group", "reason", "dose", "side", "title", "author", "cover"} <= rx["items"][0].keys()
    me.post(f"{link}/share")
    assert me.get(link).json()["shared"] is True
    assert TestClient(app).get(link).status_code == 404  # 공유해도 요약과 추천 이유는 나만 본다


def test_titles_are_escaped(me, db):
    db.execute("update books set title = '<script>x</script>'")
    text = me.get(send(me).json()["url"]).text
    assert "<script>x" not in text and "&lt;script&gt;x" in text


def test_books_without_a_drawing_show_their_title_on_a_plain_cover(me):
    text = me.get(send(me).json()["url"]).text
    assert "book-blank-" in text and "<figcaption" in text
    assert text.count('class="card pick"') == 1 and "data-card=" in text


def test_crisis_works_without_database(me, monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "postgresql://127.0.0.1:1/none")
    assert send(me, "이제 다 그만두고 죽고싶어").json() == {"status": "crisis"}


def test_help_page_is_plain(me):
    text = me.get("/help").text
    assert 'href="tel:109"' in text and 'href="tel:15770199"' in text
    assert "<img" not in text and "냥" not in text and "공유" not in text


def test_ai_error_is_503_and_log_has_no_worry(me, monkeypatch, caplog):
    def broken(*args):
        raise llm.LLMError("응답 오류: 500")

    monkeypatch.setattr(llm, "complete_json", broken)
    response = send(me)
    assert response.status_code == 503 and "비밀단어" not in response.text + caplog.text


def test_ask_then_answer(me, ai):
    ai(FakeAI(picks(1, 2), ambiguous=True))
    assert send(me).json() == {"status": "ask"}
    assert send(me, answer="warmth").json()["status"] == "ready"


def test_unknown_addresses_are_404_pages(me):
    for path in ("/p/none", f"/p/{uuid4()}", "/v1/books/0/libraries?region=99", "/v1/books/9999999999999/libraries?region=11"):
        response = me.get(path)
        assert response.status_code == 404 and "그런 물약은 없다냥" in response.text, path


def test_only_given_prescriptions_count(me, ai, db):
    ai(FakeAI(picks(1, 2), ambiguous=True))
    for _ in range(4):
        assert send(me).json() == {"status": "ask"}
    ai(FakeAI(picks(99), picks(99)))
    assert send(me, answer="skip").status_code == 503
    assert {row[0] for row in db.execute("select count from visits_daily").fetchall()} == {0}


LIBRARY = {
    "libCode": "111111", "libName": "가까운도서관", "address": "대구광역시 중구 2&middot;28길 9",
    "tel": "02-1", "closed": "월", "homepage": "", "latitude": "35.8", "longitude": "128.5",
}  # fmt: skip


@pytest.fixture
def data4library(monkeypatch):
    asked = []
    answers = {
        "libSrch": {"libs": [{"lib": LIBRARY}, {"lib": {**LIBRARY, "latitude": ""}}, {"lib": {"latitude": "35.8", "longitude": "128.5"}}]},
        "libSrchByBook": {"libs": [{"lib": LIBRARY}]},
        "bookExist": {"result": {"hasBook": "Y", "loanAvailable": "Y"}},
    }

    def handle(request):
        asked.append(request.url)
        return httpx.Response(200, json={"response": answers[request.url.path.rsplit("/", 1)[-1]]})

    real = httpx.Client
    monkeypatch.setattr(rx.httpx, "Client", lambda: real(transport=httpx.MockTransport(handle)))
    return asked


def test_library_answers_are_reused(me, db, data4library, caplog):
    book = "0"  # 시험용 책의 ISBN
    for _ in range(2):
        assert me.get("/v1/places").json() == [[35.8, 128.5, "22"]]
        assert me.get(f"/v1/books/{book}/libraries?region=22").json()[0]["address"] == "대구광역시 중구 2·28길 9"
        assert me.get(f"/v1/books/{book}/libraries/111111/loan").json() == {"available": True}
    assert len(data4library) == 3
    # 하루가 지나면 대출 여부만, 일주일이 지나면 소장 도서관도 다시 묻는다
    for days, asked in ((1, 4), (7, 6)):
        db.execute("update library_cache set day = day - %s", (days,))
        me.get(f"/v1/books/{book}/libraries?region=22")
        me.get(f"/v1/books/{book}/libraries/111111/loan")
        assert len(data4library) == asked
    assert "library-key" not in caplog.text


def test_shelf_books_have_library_search_too(me, data4library):
    assert me.get("/v1/books/9791161571188/libraries?region=22").status_code == 200
    assert "도서관 찾기" in me.get("/symptoms/two-am").text


def test_library_limit_and_failure_are_503(me, db, data4library):
    db.execute(f"insert into usage_daily (day, library_calls) values ({libraries.TODAY}, {libraries.CALLS_PER_DAY})")
    assert me.get("/v1/places").status_code == 503 and data4library == []


@pytest.mark.parametrize(
    "address, code",
    [("서울특별시 중구", "11"), ("경기도 광주시", "31"), ("광주광역시 북구", "24"), ("전라남도 여수시", "36"), ("미정", "")],
)
def test_region_of(address, code):
    assert libraries.region_of(address) == code


def test_engine_constant_matches_page(me):
    assert f"책은 {engine.REPLACES}번 더" in me.get(send(me).json()["url"]).text
