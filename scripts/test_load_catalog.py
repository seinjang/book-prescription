import load_catalog as lc

BOOK = {"isbn13": "1", "title": "책", "author": "나", "kdc": "181", "description": "글"}
PROFILE = {
    "isbn13": "1", "version": "3", "model": "m", "group": "wisdom", "states": ["지침"], "needs": ["쉼"],
    "audience": "누구나", "weight": 2, "difficulty": 1, "cautions": [],
}  # fmt: skip


def test_row_has_no_library_text():
    row = lc.candidates([{**BOOK, "description": "도서관 추천 글"}], [PROFILE])[0]
    assert row["group"] == "wisdom" and "지침. 쉼" in row["profile_text"]
    assert "도서관 추천 글" not in str(row)


def test_fiction_is_always_warmth():
    assert lc.candidates([{**BOOK, "kdc": "813.7"}], [PROFILE])[0]["group"] == "warmth"


def test_one_warning_anywhere_is_enough():
    old = {**PROFILE, "version": "2", "cautions": ["자살 소재"]}
    assert lc.candidates([BOOK], [old, PROFILE]) == []
    assert lc.candidates([{**BOOK, "description": "스스로 목숨을 끊은 친구"}], [PROFILE]) == []


def test_unsafe_or_unknown_books_are_left_out():
    unsafe = {**PROFILE, "cautions": ["자살 소재"]}
    unknown = {**PROFILE, "group": "none"}
    assert lc.candidates([BOOK], [unsafe]) == lc.candidates([BOOK], [unknown]) == []


def test_profile_of_removed_book_is_ignored():
    assert lc.candidates([], [PROFILE]) == []
