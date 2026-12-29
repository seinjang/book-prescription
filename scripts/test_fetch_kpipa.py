import fetch_kpipa as fk

BOOK = {"title": "플로팅 아일랜드 : 떠다니는 섬", "author": "지은이: 김려령/ 이주미 그림", "publisher": "비룡소(민음사)", "year": "2017"}
RECORD = {"TITLE": "(장편) 플로팅 아일랜드", "AUTHOR": "김려령 지음", "PUBLISHER": "비룡소", "EA_ISBN": "9788949121741",
          "EBOOK_YN": "N", "PUBLISH_PREDATE": "20170101"}  # fmt: skip


def test_match_needs_title_author_and_publisher():
    assert fk.match(BOOK, [RECORD]) == RECORD
    for field, other in (("TITLE", "섬"), ("AUTHOR", "다른이"), ("PUBLISHER", "창비"), ("EA_ISBN", ""), ("EBOOK_YN", "Y")):
        assert fk.match(BOOK, [{**RECORD, field: other}]) is None, field


def test_match_prefers_closest_edition():
    old = {**RECORD, "PUBLISH_PREDATE": "20010101"}
    assert fk.match(BOOK, [old, RECORD, {**RECORD, "PUBLISH_PREDATE": ""}]) == RECORD


def test_nothing_to_compare_is_no_match():
    assert fk.match({**BOOK, "author": ""}, [RECORD]) is None
    assert fk.match(BOOK, [{**RECORD, "PUBLISHER": ""}]) is None
