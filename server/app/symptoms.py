"""약장에 진열하는 증상과 미리 만든 처방."""

import json
from pathlib import Path
from typing import NamedTuple


class Group(NamedTuple):
    name: str
    mark: str
    base: str
    dark: str
    light: str
    liquid: int  # 조제 화면의 솥 색 번호


class Symptom(NamedTuple):
    slug: str
    name: str
    group: str
    worry: str  # 이 물약에 어울리는 책을 찾을 때 쓰는 고민. 화면에는 나오지 않는다


class Book(NamedTuple):
    isbn: str
    title: str
    author: str
    why: str
    dose: str
    side: str
    weight: int  # 1 가벼움, 5 무거움
    cover: str  # static/img/book-{cover}.png


GROUPS = {
    "warmth": Group("온기", "하트", "#d95f78", "#8b2f4c", "#f49aa8", 0),
    "wisdom": Group("지혜", "마법사 모자", "#8d6cda", "#4a3190", "#c0a8f8", 1),
    "adventure": Group("모험", "나침반", "#46a5bb", "#1c5d75", "#96d9e4", 2),
    "courage": Group("용기", "검", "#dfa03d", "#6e430f", "#f8d58c", 3),
}

# 순서가 병 그림 번호다. 책은 shelf.json에 있고, 물약마다 첫 책은 직접 고른 것이다
SYMPTOMS = [
    Symptom(
        "sunday-sigh", "일요일 저녁 급성 한숨", "warmth",
        "일요일 저녁만 되면 내일 회사 갈 생각에 한숨이 나와. 일하는 게 서럽고 지쳐",
    ),
    Symptom(
        "quit-urge", "퇴사 충동 재발", "courage",
        "회사를 그만두고 싶은 마음이 자꾸 올라와. 그만둘지, 일하는 방식을 바꿀지 모르겠어",
    ),
    Symptom(
        "feed-overdose", "남의 피드 과다 열람", "wisdom",
        "SNS에서 남들 사는 모습을 보면 내가 초라해 보여. 자꾸 비교하게 돼",
    ),
    Symptom(
        "cannot-refuse", "거절 불능", "wisdom",
        "부탁을 거절하지 못해서 늘 내가 손해 보는 것 같아. 남의 눈치를 많이 봐",
    ),
    Symptom(
        "phone-attached", "휴대폰 분리 불가", "adventure",
        "휴대폰을 손에서 놓지 못해 아무것도 집중이 안 돼. 화면 밖 세상이 그리워",
    ),
    Symptom(
        "blanket-kick", "이불 속 흑역사 재생", "warmth",
        "잠들기 전에 예전에 창피했던 일이 떠올라 이불을 차. 실수한 나를 다독이고 싶어",
    ),
    Symptom(
        "from-tomorrow", "만성 내일부터", "courage",
        "해야 할 일을 자꾸 내일로 미뤄. 작게라도 시작하는 방법이 필요해",
    ),
    Symptom(
        "same-day", "어제와 오늘 구분 불가", "adventure",
        "매일 똑같은 하루라 어제와 오늘이 구분이 안 돼. 신기하고 새로운 세상 이야기가 필요해",
    ),
    Symptom(
        "two-am", "새벽 두 시의 허전함", "warmth",
        "새벽에 혼자 깨어 있으면 이유 없이 허전하고 외로워",
    ),
    Symptom(
        "family-talk", "가족 대화 3분 한계", "courage",
        "가족과 이야기만 하면 금방 싸우게 돼. 상처 주지 않고 말하는 법을 알고 싶어",
    ),
    Symptom(
        "nothing-to-read", "읽을 책 없음 증후군", "warmth",
        "고민은 없고 그냥 재미있는 소설이 필요해. 밤새 푹 빠져서 책장이 술술 넘어가는 이야기",
    ),
    Symptom(
        "after-goodbye", "이별 뒤 긴 주말", "warmth",
        "사랑하던 사람과 헤어지고 나니 주말이 너무 길어. 빈자리가 크게 느껴져",
    ),
    Symptom(
        "sudden-anger", "욱하는 마음 급발진", "wisdom",
        "별것 아닌 일에 욱하고 화를 내고 나서 후회해. 내 감정이 왜 이러는지 알고 싶어",
    ),
    Symptom(
        "burnout-light", "번아웃 경고등 점등", "wisdom",
        "열심히만 살다가 지쳐서 아무 의욕이 없어. 왜 이렇게까지 일하고 있는지 모르겠어",
    ),
    Symptom(
        "new-decade", "나이 앞자리 교체 충격", "wisdom",
        "나이 앞자리가 바뀌고 나니 이대로 살아도 되는지 모르겠어. 나이 드는 일을 생각하게 돼",
    ),
    Symptom(
        "no-trip", "여행 못 간 지 백 일째", "adventure",
        "여행을 못 간 지 오래돼서 답답해. 멀리 떠난 기분이 드는 여행 이야기가 필요해",
    ),
    Symptom(
        "lost-curiosity", "호기심 장기 실종", "adventure",
        "어른이 되고 나서 궁금한 게 없어졌어. 쉽고 재미있는 과학이나 수학 이야기로 머리를 깨우고 싶어",
    ),
    Symptom(
        "what-to-eat", "오늘 뭐 먹지 반복", "adventure",
        "매일 뭐 먹을지 고민하는 게 지겨워. 음식에 담긴 재미있는 이야기가 궁금해",
    ),
    Symptom(
        "first-sentence", "첫 문장 앞 얼음", "courage",
        "글을 써야 하는데 첫 문장부터 막혀. 글쓰기를 시작하는 방법이 필요해",
    ),
    Symptom(
        "slip-rewind", "말실수 자동 되감기", "courage",
        "말하고 나서 괜히 말했다고 후회해. 사람들과 편하게 대화하는 방법을 배우고 싶어",
    ),
]
SHELF = {
    slug: [Book(**book) for book in books]
    for slug, books in json.loads((Path(__file__).parent / "shelf.json").read_text(encoding="utf-8")).items()
}


def swap(books: list, current: Book, reason: str) -> Book:
    """바꿔 줄 책. 진열 순서대로 다음 책을 주되, 무겁거나 가볍다고 하면 그에 맞는 책을 먼저 찾는다."""
    at = books.index(current)
    others = books[at + 1 :] + books[:at]
    if reason == "heavy":
        fit = [book for book in others if book.weight < current.weight]
    elif reason == "light":
        fit = [book for book in others if book.weight > current.weight]
    else:
        fit = others
    return (fit or others or [current])[0]
