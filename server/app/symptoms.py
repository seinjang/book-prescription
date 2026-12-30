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
    Symptom(
        "pet-longing", "랜선 집사 만성 그리움", "warmth",
        "강아지나 고양이와 함께 살고 싶은데 그럴 수 없어. 동물과 사람이 함께 지내는 다정한 이야기로 마음을 채우고 싶어",
    ),
    Symptom(
        "drama-over", "드라마 완결 뒤 공허", "warmth",
        "푹 빠져 보던 드라마가 끝나서 허전해. 인물들이 살아 있고 오래 여운이 남는 긴 소설이 필요해",
    ),
    Symptom(
        "old-days", "옛날 생각 과다 분비", "warmth",
        "어린 시절과 옛 동네가 자꾸 그리워. 지나간 시절과 추억을 다정하게 들려주는 이야기를 읽고 싶어",
    ),
    Symptom(
        "tear-button", "눈물 버튼 고장", "warmth",
        "요즘 울고 싶은데 눈물이 안 나. 가족과 사람 사이의 정이 담긴 이야기를 읽고 시원하게 울고 싶어",
    ),
    Symptom(
        "rainy-day", "비 오는 날 감성 범람", "warmth",
        "비가 오면 괜히 감성적이 돼. 창가에서 천천히 읽기 좋은 시집이나 잔잔한 산문이 필요해",
    ),
    Symptom(
        "salary-gone", "월급 통장 순간 이동", "wisdom",
        "월급이 들어오자마자 사라져. 돈과 경제가 어떻게 돌아가는지 쉽게 알고 싶어",
    ),
    Symptom(
        "news-sigh", "뉴스 시청 후 답답함", "wisdom",
        "뉴스를 보면 세상이 왜 이런지 답답해. 우리 사회의 문제를 차근차근 이해하고 싶어",
    ),
    Symptom(
        "overthinking", "생각 꼬리물기 무한 반복", "wisdom",
        "걱정이 꼬리에 꼬리를 물고 멈추지 않아. 머릿속이 왜 이렇게 시끄러운지, 마음이 어떻게 움직이는지 알고 싶어",
    ),
    Symptom(
        "read-people", "사람 속마음 해독 실패", "wisdom",
        "사람들이 왜 그렇게 행동하는지 도무지 모르겠어. 인간의 심리와 본성을 알려 주는 책이 필요해",
    ),
    Symptom(
        "meaning-search", "인생 의미 검색 결과 없음", "wisdom",
        "무엇을 위해 사는지 모르겠어. 어렵지 않은 철학이나 고전으로 삶의 방향을 생각해 보고 싶어",
    ),
    Symptom(
        "no-hobby", "취미란 공백 발작", "adventure",
        "취미가 뭐냐고 물으면 할 말이 없어. 음악, 운동, 수집처럼 무언가에 푹 빠진 사람들의 이야기를 읽고 새 취미를 찾고 싶어",
    ),
    Symptom(
        "museum-door", "미술관 앞 머뭇거림", "adventure",
        "미술관에 가면 뭘 봐야 할지 모르겠어. 그림과 화가 이야기를 쉽고 재미있게 알고 싶어",
    ),
    Symptom(
        "night-sky", "우주 멍 금단 증상", "adventure",
        "밤하늘을 올려다본 지 오래됐어. 별과 우주 이야기를 읽으며 멍하니 아득해지고 싶어",
    ),
    Symptom(
        "plant-fail", "화분 살리기 연속 실패", "adventure",
        "식물을 키우면 자꾸 죽어. 나무와 풀, 숲과 자연이 사는 모습을 알려 주는 이야기가 궁금해",
    ),
    Symptom(
        "history-blank", "역사 시간 기억 상실", "adventure",
        "학교에서 배운 역사가 하나도 기억나지 않아. 옛날 사람들이 어떻게 살았는지 이야기처럼 재미있게 읽고 싶어",
    ),
    Symptom(
        "messy-desk", "책상 정리 3년째 예정", "courage",
        "집도 책상도 어질러져 있는데 손을 못 대겠어. 물건과 생활을 단순하게 정리하는 방법이 필요해",
    ),
    Symptom(
        "dusty-shoes", "운동화 먼지 축적", "courage",
        "운동해야지 하고 운동화만 사 뒀어. 몸을 움직이고 건강한 생활을 시작하는 방법을 알고 싶어",
    ),
    Symptom(
        "meeting-voice", "회의 중 목소리 실종", "courage",
        "회의만 하면 할 말을 못 하고 돌아와서 후회해. 내 생각을 정리해서 말하고 일 잘하는 방법을 배우고 싶어",
    ),
    Symptom(
        "new-start", "새 출발 앞 발 동동", "courage",
        "하고 싶은 일이 생겼는데 실패할까 봐 시작을 못 하겠어. 새로운 일에 도전한 사람들의 이야기와 방법이 필요해",
    ),
    Symptom(
        "time-thief", "시간 도둑 검거 실패", "courage",
        "하루 종일 바빴는데 한 일이 없어. 시간을 잘 쓰고 중요한 일에 집중하는 방법이 필요해",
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
