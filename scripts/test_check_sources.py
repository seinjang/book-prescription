import pytest

import check_sources as cs

OK = {
    "isbn13": "9788900000001",
    "title": "가",
    "author": "나",
    "kdc": "813",
    "description": "다" * 100,
}


def test_usable_requires_description_of_100_chars():
    short = {**OK, "description": "다" * 99}
    assert cs.summarize([OK, short]) == {"total": 2, "usable": 1, "usable_ratio": 0.5}


def test_empty_sample():
    assert cs.summarize([]) == {"total": 0, "usable": 0, "usable_ratio": 0.0}


@pytest.mark.parametrize("field", ["isbn13", "title", "author", "kdc"])
def test_missing_field_is_not_usable(field):
    assert cs.summarize([{**OK, field: ""}])["usable"] == 0


def test_html_does_not_count_as_description():
    assert cs.plain_text("<p>안녕&nbsp;<b>하세요</b></p>") == "안녕 하세요"


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("978-89-0000-000-1", "9788900000001"),
        ("8900000001 9788900000001", "9788900000001"),
        ("8900000001", ""),
        (None, ""),
    ],
)
def test_isbn13(raw, expected):
    assert cs.isbn13(raw) == expected


def test_parse_librarian_picks():
    xml = """<channel><totalCount>1084</totalCount><list><item>
      <recomtitle><![CDATA[가]]></recomtitle><recomauthor>나</recomauthor>
      <recomcallno>813.7-1</recomcallno><recomisbn>9788900000001</recomisbn>
      <recomcontens><![CDATA[<p>소개</p>]]></recomcontens>
    </item></list></channel>"""
    total, books = cs.parse_picks(xml)
    assert total == 1084
    assert books == [{**OK, "kdc": "813.7-1", "description": "소개"}]


def test_unknown_librarian_tags_are_not_reported_as_zero_books():
    with pytest.raises(cs.SourceError, match="형식"):
        cs.parse_picks("<channel><totalCount>5</totalCount><list><item><new_title>가</new_title></item></list></channel>")


def test_no_librarian_picks_is_not_an_error():
    assert cs.parse_picks("<channel><totalCount>0</totalCount></channel>") == (0, [])


def test_librarian_error_is_reported():
    with pytest.raises(cs.SourceError, match="011"):
        cs.parse_picks("<error><error_code>011</error_code><msg>인증키 오류</msg></error>")


def test_data4library_error_is_reported():
    with pytest.raises(cs.SourceError, match="인증키"):
        cs.data4library_body({"response": {"error": "유효하지 않은 인증키"}})


def test_network_error_never_shows_key(monkeypatch):
    def fail(url, timeout):
        raise OSError(f"cannot open {url}")

    monkeypatch.setattr(cs, "urlopen", fail)
    with pytest.raises(cs.SourceError) as error:
        cs.fetch("https://example.com/api", {"authKey": "SECRET"})
    assert "SECRET" not in str(error.value)
    assert error.value.__cause__ is None and error.value.__suppress_context__


def test_load_keys(tmp_path):
    env = tmp_path / ".env"
    env.write_text("# 주석\nBP_DATA4LIBRARY_KEY=a=b\nBP_NL_KEY = 'c' \n", encoding="utf-8-sig")
    assert cs.load_keys(env) == ("a=b", "c")


def test_library_key_is_optional(tmp_path):
    env = tmp_path / ".env"
    env.write_text("BP_DATA4LIBRARY_KEY=a\nBP_NL_KEY=\n", encoding="utf-8")
    assert cs.load_keys(env) == ("a", "")


def test_data4library_key_is_required(tmp_path):
    env = tmp_path / ".env"
    env.write_text("BP_DATA4LIBRARY_KEY=\nBP_NL_KEY=c\n", encoding="utf-8")
    with pytest.raises(cs.SourceError, match="BP_DATA4LIBRARY_KEY"):
        cs.load_keys(env)


def test_env_saved_as_txt_by_notepad(tmp_path):
    (tmp_path / ".env.txt").write_text("BP_DATA4LIBRARY_KEY=a\n", encoding="utf-8")
    assert cs.load_keys(tmp_path / ".env") == ("a", "")


@pytest.mark.parametrize("nl_key", ["k2", ""])
def test_run_reports_summary_without_description(monkeypatch, tmp_path, nl_key):
    (tmp_path / ".env").write_text(f"BP_DATA4LIBRARY_KEY=k1\nBP_NL_KEY={nl_key}\n", encoding="utf-8")
    book = {
        "isbn13": "9788900000001",
        "bookname": "가",
        "authors": "나",
        "class_no": "813",
        "description": "비밀소개" * 30,
    }
    answers = {
        "loanItemSrch": {"docs": [{"doc": {"isbn13": "9788900000001"}}]},
        "srchDtlList": {"detail": [{"book": book}]},
        "libSrchByBook": {"libs": [{"lib": {"libCode": "1"}}]},
        "bookExist": {"result": {"hasBook": "Y", "loanAvailable": "N"}},
    }

    def fake_fetch(url, params):
        if url == cs.PICKS_URL:
            assert nl_key
            return "<r><totalCount>100</totalCount><item><recomtitle>가</recomtitle></item></r>"
        return cs.json.dumps({"response": answers[url.rsplit("/", 1)[1]]})

    monkeypatch.setattr(cs, "ROOT", tmp_path)
    monkeypatch.setattr(cs, "fetch", fake_fetch)
    monkeypatch.setattr(cs.time, "sleep", lambda _: None)
    report = cs.run()
    assert "| 정보나루: 인기 대출 도서 | 1 | 1 | 100% |" in report
    if nl_key:
        assert "| 정보나루: 사서추천 도서 | 4 | 0 | 0% |" in report
        assert "사서추천도서: 400권" in report
    else:
        assert "사서추천도서: 키가 없어 건너뜀" in report
        assert "추천 글만" not in report
    assert "대출 가능 여부: 제공함" in report
    assert not any(secret in report for secret in ("비밀소개", "k1", "k2"))
