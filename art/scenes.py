"""책마다 하나씩 그린 표지 장면. 실제 표지를 보지 않고 제목과 내용으로 새로 그렸다. 열쇠는 ISBN 뒤 다섯 자리다."""

import math
import random

from covers import INK, X0, X1, Y0, Y1, bands, cloud, disc, person, stars
from props import *

SCENES = {}


def scene(tail):
    def add(draw):
        assert tail not in SCENES, tail
        SCENES[tail] = draw
        return draw

    return add


# ── 일요일 밤 한숨 ──


@scene("93703")  # 월요일의 문장들: 창가 책상 위 월요일 달력과 펼친 책
def _(d):
    room(d, "#f2b3b0", "#a8694a", 82, "#eaa4a4")
    window(d, 13, 42, 28, 28, "#ffe59a", "#ffffff")
    sun(d, 27, 58, 5, rays=False)
    bars(d, 13, 42, 28, 28, "#ffffff")
    rect(d, 48, 44, 71, 68, "#fffaf0")
    rect(d, 48, 44, 71, 50, "#e8475f")
    for i in range(12):
        x, y = 51 + i % 5 * 4, 54 + i // 5 * 5
        d.rectangle((x, y, x + 1, y + 1), fill="#e8475f" if i == 1 else "#b9a58a")
    disc(d, 55, 54, 3, None, "#e8475f")
    table(d, 82)
    book(d, 32, 90)
    mug(d, 60, 91, "#46a5bb")


@scene("47383")  # 내 정원의 로봇: 꽃밭에 앉은 녹슨 로봇
def _(d):
    sky(d, "day", 80)
    cloud(d, 50, 44, 22, "#ffffff", "#c6ebf5")
    for i in range(7):
        rect(d, 10 + i * 10, 66, 17 + i * 10, 84, "#fff4dc", "#c9b490")
    ground(d, 82, "#6fbf5f", "#4e8a4a")
    line(d, INK, 38, 52, 38, 47)
    disc(d, 38, 46, 1, "#e8475f")
    rect(d, 28, 52, 48, 66, "#c2cad8")
    rect(d, 31, 56, 45, 62, "#1b2440")
    for x in (34, 41):
        d.rectangle((x, 57, x + 1, 60), fill="#96e4ee")
    rect(d, 30, 67, 46, 84, "#d9a06a")
    rect(d, 34, 71, 42, 77, "#fff4dc")
    heart(d, 38, 73, 1, o=None)
    for x in (24, 49):
        rect(d, x, 69, x + 3, 80, "#c2cad8")
    for x in (28, 40):
        rect(d, x, 85, x + 8, 90, "#8a96b0")
    flower(d, 52, 80, "#ffd35c", 9)
    for x, y, c in ((14, 92, "#d95f78"), (22, 96, "#ffffff"), (62, 91, "#8d6cda"), (70, 95, "#d95f78"), (55, 97, "#ffffff")):
        flower(d, x, y, c)


@scene("23072")  # 영국에서 사흘 프랑스에서 나흘: 바다를 사이에 둔 두 집과 그 사이 배
def _(d):
    sky(d, "dawn", 78)
    sea(d, 78)
    d.polygon([(X0, 74), (30, 74), (34, 82), (X0, 86)], fill="#6fbf5f")
    d.polygon([(X1, 72), (56, 72), (50, 80), (X1, 86)], fill="#c5b45c")
    house(d, 21, 76, 16, 11, "#fff4dc", "#8d6cda")
    house(d, 66, 75, 16, 11, "#ffe0a0", "#d9774a")
    boat(d, 40, 92, "#d95f78", "#ffffff", "#46a5bb")
    line(d, "#ffffff", 14, 97, 34, 97)


@scene("63912")  # 오늘도 흔들리는 중입니다: 나무에 매단 그네를 타는 사람
def _(d):
    sky(d, "rose", 86)
    ground(d, 86, "#8fc78a", "#4e8a4a")
    rect(d, 11, 40, 17, 88, "#8a5240")
    rect(d, 11, 50, 66, 53, "#8a5240")
    for x, y, r in ((16, 46, 9), (30, 45, 8), (46, 46, 8), (60, 47, 7), (71, 50, 6)):
        disc(d, x, y, r, "#6fbf5f", "#4e8a4a")
    line(d, "#fff4dc", 36, 54, 44, 80)
    line(d, "#fff4dc", 48, 54, 56, 77)
    person(d, 50, 79, "#d95f78")
    line(d, INK, 53, 78, 59, 75)
    line(d, "#8a5240", 42, 81, 58, 77, w=2)
    grass(d, 95)
    for x, y in ((30, 70), (64, 66), (24, 80)):
        d.ellipse((x, y, x + 3, y + 1), fill="#6fbf5f")


@scene("39423")  # 애쓰다 지친 나를 위해: 소파에 녹아내리듯 누운 사람과 고양이
def _(d):
    room(d, "#8b5a7a", "#6b4338", 86)
    window(d, 48, 52, 22, 17, "#1e2850")
    moon(d, 60, 60, 4, "#1e2850")
    lamp(d, 17, 75, "#f6c453", "#b87a7c")
    d.rounded_rectangle((12, 70, 74, 88), 4, fill="#46a5bb", outline=INK)
    d.rounded_rectangle((12, 79, 74, 91), 3, fill="#5fbccf", outline=INK)
    for x in (12, 68):
        d.rounded_rectangle((x, 75, x + 7, 92), 2, fill="#3a8fa8", outline=INK)
    d.ellipse((21, 71, 30, 80), fill="#ffd9b0", outline=INK)
    d.pieslice((20, 70, 30, 80), 140, 300, fill="#5c3431", outline=INK)
    line(d, INK, 25, 76, 27, 76)
    d.rounded_rectangle((29, 73, 66, 81), 3, fill="#fff4dc", outline=INK)
    for x in (36, 46, 56):
        line(d, "#d95f78", x, 74, x, 80)
    cat(d, 50, 74, "#e8973f", 1, True)


@scene("00363")  # 나에게 더 잘해주고 싶다: 거울 속 나에게 꽃을 건네는 사람
def _(d):
    room(d, "#f7d0c4", "#c9785a", 88, "#f2c0b4")
    d.ellipse((38, 52, 74, 96), fill="#c48a5e", outline=INK)
    d.ellipse((41, 55, 71, 93), fill="#d8f6fa", outline=INK)
    bust(d, 57, 86, "#d95f78", "#5c3431", "shut", "smile", True)
    d.arc((38, 52, 74, 96), 0, 360, fill=INK)
    d.arc((39, 53, 73, 95), 0, 360, fill="#c48a5e")
    d.arc((41, 55, 71, 93), 0, 360, fill=INK)
    person(d, 22, 92, "#d95f78")
    line(d, "#ffd9b0", 24, 86, 29, 84)
    flower(d, 30, 86, "#ffd35c", 7)
    heart(d, 33, 64, 1)
    heart(d, 18, 66, 1, "#f6c453")


@scene("73005")  # 모두 너와 이야기하고 싶어 해: 불 켜진 창마다 떠오른 말풍선
def _(d):
    sky(d, "dusk", 90)
    ground(d, 92, "#3a2a4a", INK)
    block(d, 11, 92, 18, 26, "#8b4a6a", seed=2)
    block(d, 32, 92, 20, 34, "#5f4ba6", seed=1)
    block(d, 55, 92, 19, 24, "#a8694a", seed=3)
    for x, y, c, t in ((12, 53, "#ffffff", 1), (34, 45, "#ffe48a", -1), (54, 55, "#96d9e4", -1)):
        y = max(y, 50)
        bubble(d, x, y, x + 15, y + 8, c, t)
        for i in range(3):
            d.rectangle((x + 4 + i * 3, y + 4, x + 5 + i * 3, y + 5), fill=INK)


# ── 퇴사 충동 ──


@scene("65262")  # 나는 왜 출근만 하면 예민해질까: 가시 돋친 채 책상에 앉은 고슴도치
def _(d):
    room(d, "#e6b85c", "#8a5240", 84)
    window(d, 50, 52, 22, 18, "#c6ebf5", "#fff4dc")
    table(d, 84)
    for i in range(9):
        poly(d, "#6b4338", 17 + i * 3, 70, 16 + i * 4 - 4, 54 + abs(i - 4) * 2, 23 + i * 3, 68)
    oval(d, 31, 75, 14, 10, "#8a5240")
    oval(d, 36, 76, 9, 8, "#ffd9b0")
    line(d, INK, 33, 72, 36, 74)
    line(d, INK, 42, 72, 39, 74)
    dots(d, INK, (35, 76), (40, 76))
    disc(d, 44, 78, 1, INK)
    line(d, INK, 36, 81, 40, 81)
    table(d, 85)
    rect(d, 52, 73, 70, 86, "#c2cad8")
    d.rectangle((54, 75, 68, 83), fill="#2b3a66")
    rect(d, 48, 87, 73, 89, "#9aa9cf")
    mug(d, 18, 93, "#d95f78")


@scene("46584")  # 잠깐 머리 좀 식히고 오겠습니다: 머리에서 김이 나는 사람이 물가에 발 담그기
def _(d):
    sky(d, "day", 76)
    cloud(d, 14, 53, 20, "#ffffff", "#c6ebf5")
    hill(d, 60, 80, 26, 14, "#8fc78a")
    pine(d, 66, 72, 20)
    pine(d, 56, 73, 16)
    sea(d, 78, "#5fbccf", "#d8f6fa")
    rect(d, X0, 82, 44, 86, "#a8694a")
    for x in (16, 26, 36):
        line(d, "#8a5240", x, 83, x, 85)
        rect(d, x + 2, 87, x + 4, 94, "#8a5240")
    person(d, 38, 82, "#f6c453")
    line(d, INK, 41, 81, 47, 82)
    line(d, "#ffd9b0", 47, 83, 47, 88)
    d.arc((43, 87, 52, 91), 0, 360, fill="#ffffff")
    for x in (34, 38, 42):
        steam(d, x, 67)
    rect(d, 24, 76, 30, 81, "#d95f78")


@scene("18044")  # 위대한 멈춤: 갈림길 앞 벤치에 앉아 쉬는 사람
def _(d):
    sky(d, "gold", 78)
    sun(d, 20, 61, 6)
    hill(d, 56, 80, 34, 16, "#a9cf7a")
    ground(d, 76, "#8fc78a", "#4e8a4a")
    poly(d, "#f3dfb4", 36, 98, 52, 98, 46, 86, 70, 76, 64, 76, 42, 84, 24, 76, 18, 76, 38, 87, o=None)
    signpost(d, 62, 95)
    bench(d, 27, 95)
    person(d, 25, 91, "#46a5bb")
    line(d, INK, 28, 90, 31, 94)


@scene("75856")  # 가짜 일 VS 진짜 일: 산더미 서류와 딱 한 장
def _(d):
    d.rectangle((X0, Y0, 43, Y1), fill="#8a96b0")
    d.rectangle((44, Y0, X1, Y1), fill="#ffd97c")
    line(d, INK, 44, Y0, 44, Y1)
    ground(d, 90, "#8a5240", INK)
    for i in range(11):
        s = (i * 7) % 5 - 2
        rect(d, 16 + s, 87 - i * 3, 36 + s, 90 - i * 3, ("#ffffff", "#e2e8f4", "#fff4dc")[i % 3])
    for x, y in ((14, 52), (34, 50)):
        poly(d, "#ffffff", x, y, x + 6, y - 2, x + 7, y + 3, x + 1, y + 5)
    paper(d, 52, 62, 70, 89, 2)
    line(d, "#4e8a4a", 55, 78, 59, 83, 67, 72, w=3)
    line(d, "#6fbf5f", 55, 78, 59, 82, 67, 71)


@scene("75215")  # 마음은 아직 수습입니다: 새싹 배지를 단 신입이 넘어진 외발자전거 줄타기
def _(d):
    sky(d, "mint")
    stars(d, 9, 8, 50, 60, ("#ffffff",))
    rect(d, X0 + 1, 82, 15, 98, "#8a5240")
    rect(d, 73, 82, X1, 98, "#8a5240")
    line(d, INK, 15, 83, 73, 83)
    disc(d, 44, 77, 6, "#d8f6fa", INK)
    disc(d, 44, 77, 1, INK)
    line(d, INK, 44, 77, 44, 70)
    person(d, 44, 70, "#d95f78")
    line(d, "#a8694a", 24, 68, 64, 60, w=2)
    heart(d, 24, 73, 1)
    line(d, INK, 24, 68, 24, 71)
    rect(d, 61, 63, 68, 68, "#a8694a")
    sprout(d, 44, 57, 3)
    for x in (26, 40, 56):
        grass(d, 97, "#4e8a4a", 9)


@scene("69948")  # 오늘도 이상한 사람 때문에 힘들었습니다: 가면 쓴 괴물 사이에서 우산을 든 사람
def _(d):
    room(d, "#7d4f16", "#4d2c0b", 90)
    for x, c, h in ((20, "#8d6cda", 26), (66, "#6fbf5f", 28)):
        d.rounded_rectangle((x - 9, 90 - h, x + 9, 93), 6, fill=c, outline=INK)
        for s in (-1, 1):
            poly(d, "#fff4dc", x + s * 7, 92 - h, x + s * 9, 85 - h, x + s * 3, 90 - h)
        d.ellipse((x - 5, 95 - h, x + 5, 103 - h), fill="#ffffff", outline=INK)
        dots(d, INK, (x, 99 - h), (x + (1 if x < 40 else -1), 99 - h))
        d.pieslice((x - 5, 99 - h, x + 5, 111 - h), 0, 180, fill="#8b2f4c", outline=INK)
        for k in (-3, 0, 3):
            dots(d, "#ffffff", (x + k, 106 - h))
    disc(d, 43, 81, 14, "#c07f2c")
    d.pieslice((31, 60, 55, 84), 180, 360, fill="#46a5bb", outline=INK)
    line(d, INK, 43, 72, 43, 86)
    person(d, 41, 94, "#d95f78")
    line(d, "#ffd9b0", 42, 86, 43, 84)


# ── 남의 피드 과다 열람 ──


@scene("03404")  # 인스타그램에는 절망이 없다: 웃는 사진 속 화면, 화면 밖 우는 얼굴
def _(d):
    room(d, "#3a2a72", "#221843", 92)
    stars(d, 5, 10, 52, 80)
    d.rounded_rectangle((13, 53, 41, 95), 3, fill="#1b2440", outline=INK)
    d.rectangle((15, 57, 39, 91), fill="#ffd97c")
    sun(d, 20, 62, 3, rays=False)
    bust(d, 27, 88, "#d95f78", "#5c3431", "shut", "smile")
    d.rectangle((14, 91, 40, 94), fill="#1b2440")
    heart(d, 36, 60, 1)
    bust(d, 60, 92, "#5d6f9e", "#5c3431", "open", "sad")
    d.rectangle((57, 77, 57, 80), fill="#96e4ee")
    d.rectangle((63, 76, 63, 79), fill="#96e4ee")
    d.rectangle((47, 92, X1, Y1), fill="#221843")


@scene("96766")  # 어른 수업: 작은 책상에 앉은 어른과 칠판
def _(d):
    room(d, "#6a55ae", "#a8694a", 84)
    rect(d, 14, 31, 74, 62, "#a8694a")
    rect(d, 16, 33, 72, 60, "#2f6b5c")
    line(d, "#ffffff", 22, 40, 40, 40)
    line(d, "#ffffff", 22, 45, 34, 45)
    heart(d, 57, 46, 2, "#ffb0c0", None)
    line(d, "#ffe48a", 22, 54, 46, 54)
    bust(d, 33, 88, "#46a5bb", "#c2cad8", "open", "smile")
    rect(d, 17, 86, 49, 90, "#d9986a")
    for x in (20, 44):
        rect(d, x, 91, x + 2, 97, "#8a5240")
    rect(d, 40, 82, 46, 85, "#d95f78")
    person(d, 64, 95, "#f6c453")
    line(d, "#ffd9b0", 61, 90, 57, 86)


@scene("13740")  # 완벽이라는 중독: 하나만 삐뚤어진 완벽한 줄
def _(d):
    bands(d, 16, Y1, ("#5f4ba6", "#7a66c2", "#9a86d8"))
    for j in range(4):
        for i in range(6):
            x, y = 13 + i * 10, 54 + j * 11
            if (i, j) == (4, 2):
                poly(d, "#f6c453", x + 3, y - 1, x + 9, y + 3, x + 5, y + 9, x - 1, y + 5)
                dots(d, INK, (x + 3, y + 3), (x + 6, y + 4))
                line(d, INK, x + 3, y + 6, x + 4, y + 6)
            else:
                rect(d, x, y, x + 7, y + 7, "#efe6ff")
                line(d, "#ffffff", x + 1, y + 1, x + 6, y + 1)


@scene("00222")  # 새는 날아가면서 뒤돌아보지 않는다: 산 위로 곧게 날아가는 새
def _(d):
    sky(d, "dawn", 90)
    sun(d, 58, 66, 9, "#ffb84a", False)
    mountain(d, 28, 98, 28, 26, "#8d7cc8", "#ffffff", "#6f5fb0")
    mountain(d, 62, 98, 24, 18, "#a493d8", "#ffffff", "#8575c4")
    fly(d, 40, 66, 8, "#ffffff")
    d.rectangle((X0, 94, X1, Y1), fill="#5f4ba6")
    cloud(d, 50, 86, 24, "#fff4ee", "#f2c4b4")


@scene("49160")  # 당신에게 일시 정지를 권유합니다: 커다란 일시 정지 버튼 위에 앉은 사람
def _(d):
    sky(d, "violet", 92)
    cloud(d, 11, 54, 18, "#c8b8f0", "#a08cd4")
    cloud(d, 56, 60, 20, "#c8b8f0", "#a08cd4")
    ground(d, 92, "#3a2a72", INK)
    disc(d, 42, 80, 16, "#d95f78", INK)
    disc(d, 42, 80, 13, "#f08a9a")
    for x in (34, 45):
        rect(d, x, 72, x + 5, 88, "#ffffff")
    person(d, 42, 64, "#f6c453")
    for x in (62, 68):
        line(d, "#efe6ff", x, 82, x + 4, 82)
        line(d, "#efe6ff", x + 1, 88, x + 5, 88)


@scene("41138")  # 혼자만의 시간이 필요한 이유: 밤바다 작은 섬 위 텐트와 등불
def _(d):
    sky(d, "night", 80)
    stars(d, 41, 26, 50, 72)
    moon(d, 62, 60, 5, "#2a3868")
    sea(d, 80, "#2b3f78", "#7c9ae0")
    d.ellipse((20, 82, 64, 98), fill="#c5b45c", outline=INK)
    d.ellipse((22, 82, 62, 93), fill="#6fbf5f")
    poly(d, "#d95f78", 26, 86, 38, 66, 50, 86)
    poly(d, "#ffe48a", 34, 86, 38, 72, 42, 86)
    person(d, 55, 88, "#46a5bb")
    candle(d, 28, 92, 3)


@scene("76280")  # 잘살지는 못해도 쪽팔리게 살지는 말자: 낡은 옷에 금빛 망토로 당당히 선 사람
def _(d):
    sky(d, "dusk", 90)
    for a in range(-3, 4):
        line(d, "#ffd08a", 42, 78, 42 + a * 14, 50)
    ground(d, 90, "#5c3a78", INK)
    poly(d, "#8a5240", 24, 98, 28, 89, 56, 89, 60, 98)
    poly(d, "#f6c453", 35, 74, 49, 74, 60, 86, 54, 89, 30, 89, 24, 85)
    d.rounded_rectangle((36, 72, 48, 83), 2, fill="#8a96b0", outline=INK)
    rect(d, 39, 76, 42, 79, "#d95f78")
    for x in (37, 44):
        rect(d, x, 83, x + 3, 89, "#5d6f9e")
    d.ellipse((36, 60, 48, 72), fill="#ffd9b0", outline=INK)
    d.pieslice((35, 58, 49, 71), 180, 360, fill="#5c3431", outline=INK)
    dots(d, INK, (40, 67), (44, 67))
    line(d, INK, 41, 70, 43, 70)


# ── 거절 불능 ──


@scene("65589")  # 나한테 왜 그래요?: 화살표가 모두 한 사람을 가리킨다
def _(d):
    bands(d, 16, Y1, ("#6d52b8", "#8d6cda", "#a98ce8"))
    disc(d, 44, 76, 19, "#c8b4f4")
    bust(d, 44, 90, "#f6c453", "#5c3431", "open", "open")
    d.rectangle((X0, 95, X1, Y1), fill="#4a3190")
    for x, y, s in ((12, 60, 1), (12, 80, 1), (76, 60, -1), (76, 80, -1)):
        poly(d, "#e8475f", x, y - 2, x + s * 8, y - 2, x + s * 8, y - 5, x + s * 14, y, x + s * 8, y + 5, x + s * 8, y + 2, x, y + 2)
    disc(d, 61, 47, 6, "#ffffff", INK)
    d.arc((59, 44, 63, 48), 180, 90, fill=INK)
    dots(d, INK, (61, 48), (61, 50))


@scene("41254")  # 나도 그렇게 생각한다: 한 얼굴 두 표정의 가면
def _(d):
    bands(d, 16, Y1, ("#3a3f86", "#5f5cae", "#8d86d0"))
    for x, c, up in ((28, "#ffe48a", 1), (57, "#96d9e4", 0)):
        d.rounded_rectangle((x - 13, 50, x + 13, 86), 10, fill=c, outline=INK)
        for s in (-5, 5):
            d.arc((x + s - 3, 60, x + s + 3, 66), 180 if up else 0, 360 if up else 180, fill=INK)
        d.arc((x - 6, 68 if up else 73, x + 6, 80 if up else 84), 20 if up else 200, 160 if up else 340, fill=INK, width=2)
        line(d, "#d95f78", x - 13, 70, x - 16, 90)
        line(d, "#d95f78", x + 13, 70, x + 16, 90)
    d.rectangle((X0, 92, X1, Y1), fill="#241a4d")
    line(d, "#c0a8f8", X0, 92, X1, 92)


@scene("35722")  # 약한 게 아니라 아팠던 것이다: 반창고를 붙인 하트를 안은 화분
def _(d):
    sky(d, "violet", 90)
    ground(d, 90, "#4a3190", INK)
    for r, c in ((27, "#9a86d8"), (21, "#b8a8e4")):
        disc(d, 43, 72, r, c)
    heart(d, 43, 68, 5)
    line(d, INK, 47, 58, 43, 64, 48, 69, 44, 76)
    poly(d, "#ffe0b8", 30, 74, 52, 60, 56, 66, 34, 80)
    poly(d, "#fff4dc", 39, 68, 45, 65, 48, 70, 42, 73, o=None)
    dots(d, "#c9a07a", (42, 69), (44, 70), (45, 68), (36, 74), (51, 65))
    flower(d, 18, 95, "#ffd35c")
    flower(d, 68, 96, "#ffffff")


@scene("83397")  # 다정함이 인격이다: 비 오는 날 고양이에게 우산을 씌워 주는 사람
def _(d):
    sky(d, "grey", 88)
    for i in range(22):
        x, y = X0 + 1 + (i * 23) % 68, 48 + (i * 17) % 40
        if not 29 < x < 71:
            line(d, "#d8f6fa", x, y, x - 1, y + 3)
    ground(d, 88, "#5d6f9e", INK)
    d.pieslice((30, 48, 70, 84), 180, 360, fill="#d95f78", outline=INK)
    for x in (43, 57):
        line(d, "#8b2f4c", 50, 49, x, 65)
    line(d, INK, 50, 66, 50, 84)
    person(d, 44, 94, "#f6c453")
    line(d, "#ffd9b0", 46, 86, 50, 82)
    cat(d, 62, 94, "#fff4dc", -1)
    d.ellipse((14, 92, 28, 95), fill="#96d9e4")


# ── 휴대폰과 한몸 ──


@scene("01644")  # 하루 5분의 초록: 들풀을 그린 스케치북과 연필
def _(d):
    sky(d, "mint")
    ground(d, 84, "#a8d49a")
    grass(d, 96)
    rect(d, 17, 45, 57, 90, "#fffaf0")
    for y in range(48, 90, 5):
        d.arc((14, y, 20, y + 3), 0, 360, fill=INK)
    line(d, "#4e8a4a", 38, 84, 38, 56)
    for y, s in ((78, 1), (73, -1), (67, 1), (62, -1)):
        d.ellipse((38 if s > 0 else 28, y - 5, 48 if s > 0 else 38, y), fill="#6fbf5f", outline="#4e8a4a")
    d.ellipse((35, 50, 41, 57), fill="#6fbf5f", outline="#4e8a4a")
    pencil(d, 50, 88, 17)
    clock(d, 68, 49, 7, (0, -4), (3, -3))


@scene("03112")  # 모든 순간의 물리학: 원자 궤도와 떨어지는 사과
def _(d):
    sky(d, "night")
    stars(d, 12, 30, 42, 95)
    for k in range(3):
        for t in range(64):
            a = t * math.pi / 32
            u, v, r = 27 * math.cos(a), 9 * math.sin(a), k * math.pi / 3
            dots(d, ("#96e4ee", "#ffe48a", "#f08a9a")[k], (round(43 + u * math.cos(r) - v * math.sin(r)), round(69 + u * math.sin(r) + v * math.cos(r))))
    disc(d, 43, 70, 7, "#e8475f", INK)
    dots(d, "#ffffff", (40, 67), (41, 66))
    line(d, "#8a5240", 43, 63, 44, 60)
    d.ellipse((44, 59, 49, 62), fill="#6fbf5f", outline=INK)
    for x, y, c in ((70, 69, "#96e4ee"), (30, 46, "#ffe48a"), (57, 46, "#f08a9a")):
        disc(d, x, y, 2, c, INK)


@scene("16529")  # 나를 부르는 숲: 큰 배낭을 메고 숲길로 들어서는 사람과 곰
def _(d):
    sky(d, "mint", 80)
    for x, y, h in ((14, 78, 26), (26, 76, 22), (61, 76, 24), (73, 78, 30)):
        pine(d, x, y, h, "#5fa58c", "#3f8570")
    ground(d, 78, "#5f9a5a", "#3f7a48")
    path(d, 44, 76, 17)
    pine(d, 15, 94, 40)
    pine(d, 73, 92, 38)
    person(d, 42, 93, "#d95f78")
    d.rounded_rectangle((37, 80, 41, 90), 1, fill="#f6c453", outline=INK)
    disc(d, 60, 76, 4, "#6b4338", INK)
    for s in (-3, 3):
        disc(d, 60 + s, 72, 1, "#6b4338", INK)
    dots(d, "#ffffff", (59, 75), (62, 75))
    bush(d, 60, 84)


@scene("50068")  # 찻잔 속 물리학: 찻잔 안에서 도는 소용돌이 은하
def _(d):
    sky(d, "teal", 88)
    table(d, 88, "#a8694a")
    d.arc((60, 62, 76, 80), 270, 100, fill=INK, width=2)
    d.pieslice((14, 36, 66, 94), 0, 180, fill="#fff4dc", outline=INK)
    line(d, "#d95f78", 20, 78, 60, 78)
    oval(d, 40, 65, 26, 9, "#fff4dc")
    oval(d, 40, 65, 23, 7, "#1d2850")
    for t in range(70):
        a, r = t / 7, t / 70
        dots(d, "#ffe7a8" if t % 3 else "#c0a8f8", (round(40 + 20 * r * math.cos(a)), round(65 + 6 * r * math.sin(a))))
    disc(d, 40, 65, 1, "#ffffff")
    for x in (30, 40, 50):
        steam(d, x, 54, "#96e4ee")
        steam(d, x, 47, "#5fa0b4")
    line(d, INK, 14, 95, 66, 95)


@scene("57074")  # 나무다시보기를 권함: 나무 한 그루를 올려다보는 돋보기
def _(d):
    sky(d, "day", 88)
    ground(d, 88, "#8fc78a", "#4e8a4a")
    rect(d, 28, 66, 34, 90, "#8a5240")
    line(d, "#6b4338", 31, 70, 31, 88)
    for x, y, r in ((20, 58, 9), (42, 58, 9), (31, 49, 11), (31, 61, 9)):
        disc(d, x, y, r, "#6fbf5f", "#4e8a4a")
    d.ellipse((22, 48, 41, 64), fill="#6fbf5f")
    lens(d, 53, 70, 12)
    d.ellipse((46, 62, 60, 76), fill="#8fd07a", outline="#4e8a4a")
    line(d, "#4e8a4a", 48, 75, 59, 63)
    for k in (0, 4, 8):
        line(d, "#4e8a4a", 50 + k, 73 - k, 54 + k, 73 - k)
    person(d, 15, 95, "#d95f78")


@scene("19300")  # 무한을 넘어서: 우주에 떠 있는 무한 기호 위를 걷는 사람
def _(d):
    sky(d, "night")
    stars(d, 77, 34, 42, 96)
    for w, c in ((7, INK), (5, "#46a5bb"), (1, "#d8f6fa")):
        d.arc((14, 66, 44, 90), 40, 320, fill=c, width=w)
        d.arc((43, 66, 73, 90), 220, 140, fill=c, width=w)
        line(d, c, 39, 69, 48, 87, w=w)
        line(d, c, 39, 87, 48, 69, w=w)
    person(d, 27, 66, "#d95f78")
    planet(d, 60, 51, 5, "#e39a5a", "#ffe7a8")
    for x, y in ((17, 48), (68, 94)):
        line(d, "#ffffff", x, y, x + 6, y - 3)


@scene("46461")  # 도시를 걷는 시간: 옛 성문과 고층 건물 사이를 걷는 사람
def _(d):
    sky(d, "dusk", 90)
    block(d, 10, 90, 14, 40, "#3d4a78", seed=2)
    block(d, 60, 90, 16, 46, "#4a5a8a", seed=1)
    ground(d, 90, "#c9a07a", INK)
    rect(d, 24, 72, 60, 90, "#c2b8a8")
    d.pieslice((36, 76, 48, 100), 180, 360, fill="#33255f", outline=INK)
    d.rectangle((36, 88, 48, 90), fill="#33255f")
    for y in (76, 81, 86):
        line(d, "#9a907f", 25, y, 34, y)
        line(d, "#9a907f", 50, y, 59, y)
    rect(d, 29, 63, 55, 71, "#d95f78")
    poly(d, "#2f6b5c", 20, 64, 29, 56, 55, 56, 64, 64)
    line(d, "#6fbf9a", 28, 58, 56, 58)
    person(d, 30, 97, "#f6c453")


# ── 이불킥 ──


@scene("22303")  # 그래서 지금 기분은 어때요?: 상담 소파와 날씨가 담긴 말풍선
def _(d):
    room(d, "#e89a9c", "#8a5240", 88, "#de8c90")
    bubble(d, 13, 52, 38, 68, "#ffffff", -1)
    cloud(d, 17, 54, 16, "#9aa9cf", "#5d6f9e")
    for x in (21, 26, 31):
        line(d, "#46a5bb", x, 65, x - 1, 67)
    bubble(d, 46, 55, 63, 67, "#ffe48a", 1)
    d.arc((51, 57, 55, 62), 180, 90, fill=INK)
    dots(d, INK, (53, 62), (53, 64))
    for x, c, s in ((25, "#46a5bb", 1), (63, "#8d6cda", -1)):
        d.rounded_rectangle((x - 9, 78, x + 9, 92), 3, fill=c, outline=INK)
        person(d, x, 87, "#fff4dc" if s > 0 else "#d95f78", "#5c3431" if s > 0 else "#c2cad8")
        rect(d, x - 10, 86, x + 10, 93, c)
    pot(d, 44, 95)


@scene("37961")  # 상냥한 사람: 눈 오는 밤 가로등 아래 목도리를 둘러 주는 두 사람
def _(d):
    sky(d, "night", 86)
    snow(d, 4, 40)
    block(d, 10, 86, 14, 26, "#33406e", seed=3)
    block(d, 62, 86, 14, 32, "#33406e", seed=2)
    ground(d, 86, "#dfe6f5", "#ffffff")
    poly(d, "#4a5080", 42, 44, 22, 90, 62, 90, o=None)
    d.ellipse((22, 86, 62, 95), fill="#fff0c0")
    line(d, INK, 42, 42, 42, 90, w=2)
    d.ellipse((37, 36, 47, 46), fill="#ffe48a", outline=INK)
    person(d, 35, 93, "#46a5bb")
    person(d, 50, 93, "#d95f78", "#8a5240")
    line(d, "#e8475f", 33, 85, 37, 85)
    line(d, "#e8475f", 37, 85, 50, 85)
    line(d, "#e8475f", 48, 85, 52, 85)
    line(d, "#e8475f", 52, 86, 53, 90)


@scene("86348")  # 인생 우화: 책에서 걸어 나온 여우와 토끼
def _(d):
    sky(d, "dusk", 88)
    stars(d, 17, 18, 28, 58)
    moon(d, 62, 40, 6, "#a34f7e")
    hill(d, 44, 90, 34, 18, "#8fc78a")
    tree(d, 60, 77, 10)
    book(d, 43, 92, 28)
    # 여우
    poly(d, "#e8973f", 14, 74, 22, 70, 24, 76, 18, 80)
    oval(d, 28, 74, 7, 6, "#e8973f")
    poly(d, "#e8973f", 29, 65, 31, 57, 35, 62, 39, 57, 41, 65, 35, 72)
    poly(d, "#ffffff", 32, 67, 38, 67, 35, 71, o=None)
    dots(d, INK, (33, 65), (37, 65), (35, 71))
    # 토끼
    oval(d, 53, 77, 5, 5, "#ffffff")
    for x in (49, 53):
        d.ellipse((x - 1, 58, x + 2, 68), fill="#ffffff", outline=INK)
    oval(d, 51, 70, 5, 4, "#ffffff")
    dots(d, INK, (49, 69), (52, 69))


@scene("88006")  # 생각의 정원: 머리에서 꽃과 나무가 자라는 사람
def _(d):
    sky(d, "rose")
    cloud(d, 12, 30, 20, "#ffffff", "#f2b3b0")
    cloud(d, 54, 38, 18, "#ffffff", "#f2b3b0")
    tree(d, 43, 66, 10)
    flower(d, 32, 67, "#ffd35c", 11)
    flower(d, 55, 67, "#8d6cda", 10)
    flower(d, 27, 69, "#ffffff", 6)
    flower(d, 60, 69, "#d95f78", 6)
    bust(d, 43, 92, "#46a5bb", "#5c3431", "shut", "smile")
    d.pieslice((28, 60, 58, 76), 180, 360, fill="#6fbf5f", outline="#4e8a4a")
    grass(d, 67, "#4e8a4a", 0)
    d.rectangle((X0, 97, X1, Y1), fill="#e89a9c")
    d.point([(20, 60), (66, 58), (18, 74), (70, 78)], fill="#d95f78")


@scene("92805")  # 당신의 4분 33초: 아무도 치지 않는 피아노와 멈춘 시계
def _(d):
    room(d, "#742f50", "#54284a", 88)
    poly(d, "#a85a72", 30, Y0, 56, Y0, 74, 92, 12, 92, o=None)
    d.ellipse((12, 86, 74, 97), fill="#c88a8c")
    poly(d, "#1b2440", 22, 70, 30, 48, 62, 44, 58, 70)
    rect(d, 20, 70, 64, 78, "#1b2440")
    d.rectangle((22, 74, 62, 77), fill="#ffffff")
    for x in range(24, 62, 3):
        line(d, INK, x, 74, x, 75 if x % 2 else 77)
    for x in (23, 60):
        rect(d, x, 79, x + 2, 92, "#1b2440")
    rect(d, 35, 85, 49, 87, "#d95f78")
    for x in (37, 47):
        line(d, INK, x, 88, x, 94)
    clock(d, 19, 52, 7, (3, 2), (0, -4))


@scene("42698")  # 유령의 마음으로: 카페 계산대에 나타난 나를 닮은 유령
def _(d):
    room(d, "#5f6fa8", "#8a5240", 82)
    window(d, 48, 42, 22, 22, "#1e2850")
    moon(d, 59, 52, 5, "#1e2850")
    shelf(d, 14, 56, 40, 2, 9)
    ghost(d, 34, 88)
    ghost(d, 56, 86, "#d8f6fa")
    table(d, 84, "#a8694a")
    mug(d, 22, 92, "#d95f78")
    mug(d, 44, 93, "#46a5bb")
    rect(d, 59, 85, 71, 93, "#c2cad8")
    d.rectangle((61, 87, 69, 89), fill="#2b3a66")


@scene("79870")  # 88번 버스의 기적: 노을 속 빨간 이층 버스
def _(d):
    sky(d, "gold", 88)
    for x, h in ((10, 24), (22, 32), (50, 28), (64, 36)):
        d.rectangle((x, 88 - h, x + 11, 88), fill="#e8a45c")
    ground(d, 88, "#8a7f8c", INK)
    for x in (14, 34, 54, 74):
        line(d, "#ffffff", x, 95, x + 8, 95)
    rect(d, 18, 54, 68, 88, "#e8475f")
    for y in (58, 73):
        for i in range(5):
            rect(d, 21 + i * 8, y, 27 + i * 8, y + 7, "#c6ebf5")
    rect(d, 61, 73, 66, 86, "#fff4dc")
    d.rectangle((19, 68, 67, 70), fill="#fff4dc")
    rect(d, 34, 66, 50, 72, "#1b2440")
    for x in (38, 44):
        d.rectangle((x, 67, x + 2, 71), outline="#ffd35c")
        dots(d, "#ffd35c", (x + 1, 69))
    for x in (29, 55):
        disc(d, x, 89, 4, "#33384f", INK)
        disc(d, x, 89, 1, "#ffffff")
    heart(d, 43, 47, 1)


# ── 내일부터 ──


@scene("64049")  # 습관의 디테일: 도미노처럼 이어지는 작은 칫솔, 운동화, 물컵
def _(d):
    sky(d, "gold", 82)
    table(d, 84)
    for i in range(7):
        x, h = 14 + i * 8, 8 + i * 5
        c = ("#d95f78", "#46a5bb", "#6fbf5f", "#8d6cda", "#f08a5a", "#2f8fa8", "#e8475f")[i]
        rect(d, x, 88 - h, x + 4, 88, c)
        line(d, "#ffffff", x + 1, 89 - h, x + 1, 86 - h // 2)
    line(d, INK, 11, 72, 16, 78)
    d.ellipse((10, 69, 13, 72), fill="#ffd9b0", outline=INK)
    flag(d, 71, 54, 10)


@scene("69127")  # 나는 고작 한번 해봤을 뿐이다: 다이빙대에서 뛰어내리는 사람
def _(d):
    sky(d, "day", 84)
    cloud(d, 50, 53, 22, "#ffffff", "#c6ebf5")
    rect(d, 12, 66, 16, 98, "#8a96b0")
    for y in range(70, 98, 4):
        line(d, INK, 13, y, 15, y)
    rect(d, 10, 63, 36, 66, "#fff4dc")
    d.rectangle((44, 66, 48, 71), fill="#d95f78", outline=INK)
    d.ellipse((47, 70, 53, 76), fill="#ffd9b0", outline=INK)
    line(d, "#5c3431", 48, 71, 50, 70)
    line(d, INK, 43, 66, 38, 61)
    line(d, INK, 46, 65, 42, 59)
    line(d, "#ffd9b0", 50, 76, 56, 82, w=2)
    d.arc((33, 60, 60, 84), 200, 270, fill="#ffffff")
    sea(d, 86, "#2f8fa8")
    for x in (52, 58, 64):
        line(d, "#ffffff", x, 86, x + (x - 58) // 2, 80)


@scene("92907")  # 나는 다시 나를 설계하기로 했다: 설계도 위에 그려진 사람과 자
def _(d):
    d.rectangle((X0, Y0, X1, Y1), fill="#2b5f9a")
    for v in range(X0, X1, 6):
        line(d, "#3f74b0", v, Y0, v, Y1)
    for v in range(52, Y1, 6):
        line(d, "#3f74b0", X0, v, X1, v)
    w = "#d8f0ff"
    d.ellipse((35, 56, 47, 68), outline=w)
    d.rounded_rectangle((33, 69, 49, 86), 3, outline=w)
    line(d, w, 33, 72, 27, 82)
    line(d, w, 49, 72, 55, 82)
    line(d, w, 38, 86, 38, 95)
    line(d, w, 44, 86, 44, 95)
    gear(d, 41, 77, 4, "#f6c453")
    line(d, "#ffe48a", 60, 56, 60, 95)
    line(d, "#ffe48a", 58, 56, 62, 56)
    line(d, "#ffe48a", 58, 95, 62, 95)
    rect(d, 11, 58, 18, 94, "#f6c453")
    for y in range(61, 94, 3):
        line(d, INK, 15 if y % 2 else 13, y, 17, y)
    pencil(d, 64, 90, 6, "#d95f78")


@scene("10251")  # 메모 습관의 힘: 벽 가득 붙은 메모지
def _(d):
    room(d, "#e6b06a", "#8a5240", 90)
    rect(d, 12, 42, 76, 84, "#c98a5a")
    for i, (x, y) in enumerate(((16, 46), (31, 44), (46, 47), (60, 45), (18, 62), (33, 60), (47, 64), (60, 61))):
        c = ("#ffe48a", "#ffb0c0", "#b8e4d2", "#c6ebf5")[i * 3 % 4]
        rect(d, x, y, x + 11, y + 12, c)
        disc(d, x + 5, y, 1, "#e8475f")
        for k in range(2):
            line(d, "#8a7a6a", x + 2, y + 5 + k * 3, x + 9 - k * 3, y + 5 + k * 3)
    line(d, "#e8475f", 21, 46, 51, 47, 38, 60)
    pencil(d, 28, 95, 14)
    paper(d, 44, 86, 64, 97, 2)


@scene("51098")  # 모모요는 아직 아흔 살: 배낭 메고 여행 떠나는 할머니
def _(d):
    sky(d, "dawn", 84)
    sun(d, 20, 62, 5)
    for x in (58, 70):
        tree(d, x, 82, 9, "#f7b7c3", "#d98a9c")
    ground(d, 82, "#b8d88a", "#6f9a4a")
    d.rounded_rectangle((26, 74, 35, 87), 2, fill="#46a5bb", outline=INK)
    poly(d, "#8d6cda", 35, 73, 46, 73, 50, 91, 33, 91)
    d.ellipse((34, 58, 49, 73), fill="#ffd9b0", outline=INK)
    d.pieslice((33, 57, 50, 72), 180, 360, fill="#eef0f6", outline=INK)
    disc(d, 41, 55, 4, "#eef0f6", INK)
    for x in (38, 45):
        d.arc((x - 2, 64, x + 2, 68), 180, 360, fill=INK)
    d.arc((39, 66, 45, 71), 20, 160, fill=INK)
    line(d, "#ffd9b0", 48, 77, 54, 80, w=2)
    line(d, "#8a5240", 54, 74, 54, 94, w=2)
    line(d, INK, 38, 92, 38, 94)
    line(d, INK, 45, 92, 45, 94)


@scene("35024")  # 심심할수록 똑똑해진다: 구름을 보며 풀밭에 누운 사람, 머리 위 전구
def _(d):
    sky(d, "day", 80)
    cloud(d, 12, 42, 24, "#ffffff", "#c6ebf5")
    cloud(d, 46, 52, 26, "#ffffff", "#c6ebf5")
    ground(d, 80, "#8fc78a", "#4e8a4a")
    grass(d, 97)
    grass(d, 84)
    d.ellipse((21, 80, 32, 91), fill="#ffd9b0", outline=INK)
    d.pieslice((20, 79, 32, 92), 90, 270, fill="#5c3431", outline=INK)
    line(d, INK, 27, 83, 29, 83)
    d.rounded_rectangle((32, 82, 50, 91), 3, fill="#f6c453", outline=INK)
    poly(d, "#5d6f9e", 50, 83, 60, 76, 68, 90, 64, 91, 59, 82, 51, 91)
    bulb(d, 26, 65, 6)


@scene("75573")  # 파이브 초이스: 다섯 갈래 길과 하나의 깃발
def _(d):
    sky(d, "gold", 66)
    ground(d, 66, "#8fc78a", "#4e8a4a")
    for x in (12, 27, 43, 59, 74):
        poly(d, "#f3dfb4", 40, 98, 46, 98, x + 2, 67, x - 2, 67, o=None)
    d.ellipse((34, 90, 52, 104), fill="#f3dfb4")
    for i, x in enumerate((13, 27, 43, 59, 73)):
        c = "#e8475f" if i == 3 else "#ffffff"
        flag(d, x - 2, 68 - (6 if i == 3 else 0), 18 if i == 3 else 11, c)
    person(d, 43, 96, "#46a5bb")
    sun(d, 27, 47, 5, rays=False)


# ── 어제와 오늘 ──


@scene("78635")  # 지금 놀러갑니다, 다른 행성으로: 튜브와 여행 가방을 든 우주인
def _(d):
    sky(d, "night", 86)
    stars(d, 63, 30, 50, 80)
    planet(d, 62, 63, 8, "#e39a5a", "#ffe7a8", stripe="#ffd08a")
    earth(d, 18, 62, 5)
    d.ellipse((-10 + X0, 84, X1 + 12, 128), fill="#d98a9c", outline=INK)
    for x, y in ((18, 92), (60, 94), (68, 90)):
        d.ellipse((x - 4, y - 1, x + 4, y + 2), fill="#b0607c")
    d.rounded_rectangle((32, 74, 46, 88), 3, fill="#ffffff", outline=INK)
    disc(d, 39, 66, 9, "#ffffff", INK)
    d.rounded_rectangle((33, 62, 45, 70), 3, fill="#2b3a66", outline=INK)
    line(d, "#96e4ee", 35, 64, 38, 64)
    d.ellipse((28, 76, 50, 84), fill="#f6c453", outline=INK)
    for x in (32, 39, 46):
        d.rectangle((x - 1, 77, x + 1, 83), fill="#e8475f")
    for x in (34, 41):
        rect(d, x, 87, x + 4, 91, "#c2cad8")
    suitcase(d, 57, 91, "#46a5bb", 11, 9)


@scene("24088")  # 세계를 정복한 식물들: 지구를 감싼 덩굴과 왕관
def _(d):
    sky(d, "gold")
    earth(d, 43, 82, 14)
    for t in range(40):
        a = t / 40 * 6.4 - 0.6
        dots(d, "#2f7a4c", (round(43 + 16 * math.cos(a)), round(82 + (10 + 4 * math.sin(3 * a)) * math.sin(a))))
    for x, y in ((27, 78), (30, 91), (44, 94), (57, 90), (60, 78), (37, 85), (51, 83)):
        d.ellipse((x - 4, y - 2, x + 3, y + 2), fill="#6fbf5f", outline="#2f7a4c")
    poly(d, "#f6c453", 34, 68, 32, 59, 38, 63, 43, 56, 48, 63, 54, 59, 52, 68)
    for x in (38, 43, 48):
        d.rectangle((x, 65, x + 1, 66), fill="#e8475f")


@scene("26442")  # 처음 읽는 지구의 역사: 지층이 드러난 땅 위 공룡과 화산
def _(d):
    sky(d, "dusk", 78)
    poly(d, "#6b4338", 44, 78, 56, 54, 64, 54, 76, 78)
    poly(d, "#e8573f", 56, 54, 64, 54, 62, 64, 60, 60, 58, 66)
    cloud(d, 48, 42, 24, "#8a7f9c", "#6a5f7c")
    d.rectangle((X0, 78, X1, Y1), fill="#6fbf5f")
    for y, c in ((82, "#c98a5a"), (87, "#e0b878"), (92, "#8a5240")):
        d.rectangle((X0, y, X1, Y1), fill=c)
        line(d, INK, X0, y, X1, y)
    disc(d, 65, 89, 2, "#fff4dc", INK)
    line(d, "#fff4dc", 16, 95, 34, 95)
    for x in (20, 24, 28):
        line(d, "#fff4dc", x, 93, x, 97)
    # 목 긴 공룡
    d.ellipse((19, 66, 39, 78), fill="#46a57c", outline=INK)
    poly(d, "#46a57c", 34, 70, 39, 50, 44, 50, 40, 73)
    d.rounded_rectangle((38, 46, 48, 52), 2, fill="#46a57c", outline=INK)
    dots(d, INK, (45, 48))
    poly(d, "#46a57c", 21, 70, 11, 77, 22, 76)
    for x in (23, 33):
        rect(d, x, 75, x + 3, 81, "#46a57c")
    d.rectangle((22, 69, 37, 74), fill="#46a57c")


@scene("56189")  # 시시콜콜한 조선의 일기들: 호롱불 아래 붓으로 일기 쓰는 선비
def _(d):
    room(d, "#e8d0a0", "#a8694a", 86)
    rect(d, 48, 44, 74, 82, "#fffaf0", "#8a5240")
    for x in (54, 61, 68):
        line(d, "#c9a07a", x, 45, x, 81)
    for y in (53, 63, 73):
        line(d, "#c9a07a", 49, y, 73, y)
    d.rounded_rectangle((20, 74, 44, 94), 5, fill="#ffffff", outline=INK)
    d.ellipse((25, 59, 39, 75), fill="#ffd9b0", outline=INK)
    rect(d, 26, 50, 38, 60, "#1b2440")
    oval(d, 32, 60, 14, 2, "#1b2440")
    dots(d, INK, (29, 67), (35, 67))
    line(d, INK, 30, 71, 34, 71)
    line(d, INK, 32, 74, 32, 77)
    rect(d, 14, 88, 60, 92, "#6b4338")
    for x in (17, 55):
        rect(d, x, 93, x + 2, 97, "#6b4338")
    rect(d, 26, 85, 44, 88, "#fffaf0")
    line(d, "#8a5240", 42, 86, 46, 76, w=2)
    line(d, INK, 41, 87, 42, 85)
    candle(d, 53, 88, 5)


@scene("34947")  # 너무 재밌어서 잠 못 드는 지구의 과학: 이불 속 손전등으로 지구본 보는 아이
def _(d):
    room(d, "#2a3868", "#54284a", 92)
    stars(d, 8, 14, 50, 62)
    poly(d, "#8a96c8", 38, 78, 62, 62, 66, 92, o=None)
    poly(d, "#ffe7a8", 40, 80, 58, 68, 60, 90, o=None)
    d.pieslice((8, 58, 50, 122), 180, 360, fill="#6f8fd8", outline=INK)
    for x, y in ((18, 72), (26, 64), (14, 84), (36, 67)):
        d.rectangle((x, y, x + 1, y + 1), fill="#ffe7a8")
    d.ellipse((20, 73, 36, 90), fill="#ffd9b0", outline=INK)
    d.pieslice((19, 71, 37, 88), 180, 360, fill="#5c3431", outline=INK)
    for x in (25, 32):
        d.rectangle((x, 81, x + 1, 83), fill=INK)
    d.arc((26, 83, 32, 88), 20, 160, fill=INK)
    rect(d, 35, 81, 43, 85, "#e8475f")
    d.rectangle((X0, 91, X1, Y1), fill="#fff4dc")
    line(d, INK, X0, 91, X1, 91)
    earth(d, 62, 78, 9)
    d.arc((50, 66, 74, 90), 300, 120, fill="#f6c453")
    rect(d, 57, 91, 67, 93, "#a8694a")


@scene("77292")  # 서른셋, 지구의 끝으로 가다: 빙하 절벽 끝에 선 사람과 오로라
def _(d):
    sky(d, "night", 82)
    stars(d, 33, 16, 50, 70)
    for i in range(X0, X1):
        y = 58 + 4 * math.sin(i / 7)
        line(d, "#4fae8a", i, y, i, y + 8)
        line(d, "#8ff0c0", i, y + 6, i, y + 9)
    sea(d, 86, "#1d3f68", "#7cc0e0")
    poly(d, "#d8f0fa", X0, 76, 44, 76, 50, 80, 42, 86, 46, 92, 34, 98, X0, 98)
    poly(d, "#9ccfe4", 50, 80, 42, 86, 46, 92, 34, 98, 28, 98, 36, 88, 34, 82, o=None)
    person(d, 40, 76, "#e8475f")
    suitcase(d, 30, 76, "#f6c453", 9, 6)
    poly(d, "#d8f0fa", 58, 90, 62, 82, 68, 85, 72, 90)


# ── 새벽 두 시 ──


@scene("57253")  # 혼자가 좋다: 달빛 드는 방 혼자 차 마시며 책 읽는 고양이
def _(d):
    room(d, "#5a3a5c", "#8a5240", 86)
    d.pieslice((22, 30, 64, 74), 180, 360, fill="#c48a5e", outline=INK)
    rect(d, 22, 52, 64, 82, "#c48a5e")
    d.pieslice((25, 33, 61, 71), 180, 360, fill="#1e2850")
    d.rectangle((25, 52, 61, 79), fill="#1e2850")
    stars(d, 14, 14, 38, 70)
    moon(d, 50, 48, 7, "#1e2850")
    rect(d, 18, 80, 68, 84, "#d9986a")
    cat(d, 35, 80, "#fff4dc", 1)
    mug(d, 55, 80, "#d95f78")
    stack(d, 22, 96, 2, 9)
    pot(d, 66, 97)


@scene("49896")  # 그 겨울의 일주일: 절벽 위 불 켜진 눈 덮인 집과 바다
def _(d):
    sky(d, "night", 84)
    snow(d, 9, 34)
    sea(d, 84, "#1d3f68", "#7c9ae0")
    poly(d, "#6a7598", X0, 78, 58, 78, 62, 84, 56, 98, X0, 98)
    poly(d, "#eef4ff", X0, 76, 58, 76, 62, 82, 50, 81, 40, 83, 24, 80, X0, 83)
    house(d, 32, 77, 28, 15, "#d98a6a", "#eef4ff")
    line(d, "#c2cad8", 42, 48, 44, 44, 42, 40)
    pine(d, 14, 78, 18, "#7ab0a0", "#4a8070")
    d.rectangle((20, 70, 23, 73), fill="#ffd35c")


@scene("11074")  # 아서 씨는 진짜 사랑입니다: 벤치에 나란히 앉은 할아버지와 소녀
def _(d):
    sky(d, "rose", 84)
    tree(d, 66, 86, 12, "#f0a060", "#c9722a", 20)
    ground(d, 84, "#c5b45c", "#8a8a3a")
    bench(d, 34, 95)
    person(d, 27, 90, "#5d6f9e", "#eef0f6")
    person(d, 39, 90, "#d95f78", "#5c3431")
    line(d, "#1b2440", 23, 77, 31, 77)
    for x in (26, 38):
        line(d, INK, x + 2, 90, x + 4, 94)
    heart(d, 33, 66, 2)
    for x, y in ((56, 92), (70, 95), (18, 96), (52, 74), (16, 72)):
        d.rectangle((x, y, x + 1, y + 1), fill="#e8773f")
    cat(d, 58, 96, "#8a5240", -1)


@scene("21575")  # 3분 명화 에세이: 미술관 벽 금빛 액자와 모래시계
def _(d):
    room(d, "#8b2f4c", "#6b4338", 88, "#7f2a45")
    rect(d, 16, 43, 56, 75, "#f6c453")
    rect(d, 19, 46, 53, 72, "#ffd9a0")
    d.rectangle((20, 62, 52, 71), fill="#5fa58c")
    sun(d, 43, 53, 4, "#e8573f", False)
    hill(d, 30, 66, 9, 7, "#3f8570")
    d.rectangle((20, 66, 52, 71), fill="#8fc78a")
    pine(d, 26, 71, 14)
    poly(d, "#ffd35c", 62, 72, 72, 72, 67, 80)
    poly(d, "#ffd35c", 67, 80, 72, 88, 62, 88)
    for y in (71, 88):
        rect(d, 60, y, 74, y + 2, "#c48a5e")
    person(d, 34, 95, "#46a5bb")
    line(d, "#f6c453", 18, 88, 18, 94)
    line(d, "#f6c453", 50, 88, 50, 94)
    d.arc((16, 78, 52, 91), 10, 170, fill="#e8475f")


@scene("13433")  # 노 피플 존: 사람 없는 카페, 빈 의자들과 팻말
def _(d):
    room(d, "#54466c", "#3a2a4a", 80)
    for x in (18, 44):
        window(d, x, 30, 22, 28, "#1d2850", "#8a7f9c")
        bars(d, x, 30, 22, 28, "#8a7f9c")
    for x in (16, 44, 70):
        line(d, "#c2cad8", x, 24, x, 34 if x == 44 else 38)
    for x in (22, 58):
        oval(d, x, 80, 10, 3, "#c98a5a")
        line(d, INK, x, 83, x, 94)
        line(d, INK, x - 5, 94, x + 5, 94)
    for x in (37, 73):
        rect(d, x - 3, 70, x - 2, 94, "#8a96b0")
        rect(d, x - 3, 83, x + 4, 85, "#d95f78")
        line(d, INK, x + 4, 85, x + 4, 94)
    rect(d, 36, 60, 52, 76, "#fff4dc")
    disc(d, 44, 68, 6, "#ffffff", "#e8475f")
    d.ellipse((43, 64, 45, 66), fill=INK)
    d.rectangle((42, 67, 46, 71), fill=INK)
    line(d, "#e8475f", 40, 64, 48, 72, w=2)


@scene("75054")  # 기쁨의 정원: 햇살 아래 꽃밭에 물 주는 사람과 나비
def _(d):
    sky(d, "day", 74)
    sun(d, 64, 38, 7)
    cloud(d, 14, 34, 24, "#ffffff", "#c6ebf5")
    hill(d, 26, 82, 26, 16, "#a9cf7a")
    house(d, 58, 74, 18, 12)
    ground(d, 74, "#6fbf5f", "#4e8a4a")
    person(d, 28, 82, "#46a5bb")
    rect(d, 25, 67, 31, 69, "#f6c453")
    line(d, "#c9722a", 23, 70, 33, 70)
    poly(d, "#d95f78", 32, 75, 38, 75, 38, 80, 32, 80)
    line(d, INK, 38, 77, 42, 74)
    for x, y in ((43, 76), (45, 78), (44, 80), (47, 81)):
        dots(d, "#d8f6fa", (x, y))
    for i in range(12):
        flower(d, 13 + i * 5 + i % 2, 97 - (i * 5) % 9, ("#d95f78", "#ffd35c", "#ffffff", "#8d6cda", "#f08a5a")[i % 5])
    for x, y, c in ((46, 56, "#ffb0c0"), (20, 52, "#ffe48a")):
        for s in (-1, 1):
            d.ellipse(sorted_wing(x, y, s), fill=c, outline=INK)
        line(d, INK, x, y - 2, x, y + 3)


def sorted_wing(x, y, s):
    a, b = x + s, x + s * 5
    return min(a, b), y - 3, max(a, b), y + 2


# ── 가족 대화 ──


@scene("67743")  # 잠시 멈춤: 말다툼하던 두 사람 사이에 놓인 모래시계
def _(d):
    room(d, "#f2c48a", "#8a5240", 86)
    bubble(d, 13, 32, 36, 46, "#ffb0a0", 0)
    bubble(d, 51, 34, 74, 48, "#96d9e4", 0)
    for x, y in ((17, 37), (55, 39)):
        line(d, INK, x, y + 4, x + 3, y, x + 6, y + 4, x + 9, y, x + 12, y + 4, x + 15, y)
    bust(d, 23, 90, "#d95f78", "#5c3431", "shut", "flat", True)
    bust(d, 64, 90, "#46a5bb", "#33384f", "shut", "flat")
    table(d, 88)
    for y in (58, 86):
        rect(d, 36, y, 51, y + 2, "#8a5240")
    poly(d, "#d8f6fa", 38, 61, 49, 61, 44, 73, 49, 85, 38, 85, 43, 73)
    poly(d, "#f6c453", 40, 65, 47, 65, 44, 72, o=None)
    poly(d, "#f6c453", 43, 78, 47, 84, 40, 84, o=None)
    line(d, "#f6c453", 43, 72, 43, 80)


@scene("61135")  # 오래가는 소통: 실로 이어진 종이컵 전화
def _(d):
    sky(d, "dawn", 86)
    ground(d, 86, "#8fc78a", "#4e8a4a")
    house(d, 17, 78, 14, 11, roof="#46a5bb")
    house(d, 70, 78, 14, 11)
    for x, c, s in ((21, "#d95f78", 1), (66, "#5d6f9e", -1)):
        person(d, x, 95, c, "#5c3431" if s > 0 else "#eef0f6")
        poly(d, "#fff4dc", x + s * 3, 83, x + s * 9, 82, x + s * 9, 88, x + s * 3, 87)
    d.arc((28, 74, 60, 92), 0, 180, fill="#e8475f")
    line(d, "#e8475f", 28, 83, 30, 85)
    for x, y in ((36, 84), (51, 84)):
        heart(d, x, y, 1)
    heart(d, 43, 60, 3)


@scene("72143")  # 굿 퀘스천: 물음표 모양 열쇠와 열리는 자물쇠
def _(d):
    sky(d, "gold")
    disc(d, 43, 62, 30, "#fff0c0")
    d.arc((42, 32, 60, 54), 180, 360, fill=INK, width=5)
    d.arc((43, 33, 59, 53), 180, 360, fill="#c2cad8", width=3)
    line(d, INK, 58, 42, 58, 52, w=5)
    line(d, "#c2cad8", 58, 42, 58, 52, w=3)
    rect(d, 34, 52, 68, 80, "#46a5bb")
    line(d, "#96e4ee", 36, 54, 66, 54)
    disc(d, 51, 63, 4, INK)
    poly(d, INK, 49, 64, 53, 64, 55, 74, 47, 74)
    d.arc((12, 58, 28, 74), 150, 70, fill="#8a4d12", width=5)
    d.arc((13, 59, 27, 73), 150, 70, fill="#e8a43d", width=3)
    line(d, "#8a4d12", 21, 73, 21, 85, w=5)
    line(d, "#e8a43d", 21, 73, 21, 84, w=3)
    disc(d, 21, 92, 3, "#e8a43d", "#8a4d12")
    for x, y in ((16, 42), (70, 40), (72, 88), (36, 90), (54, 92)):
        line(d, "#d9772a", x - 2, y, x + 2, y)
        line(d, "#d9772a", x, y - 2, x, y + 2)


@scene("52444")  # 침묵을 배우는 시간: 잔잔한 호수에 뜬 배와 빈 말풍선
def _(d):
    sky(d, "violet", 74)
    disc(d, 58, 60, 7, "#fff0c0")
    mountain(d, 24, 76, 20, 18, "#6a55ae", None, "#5a4696")
    mountain(d, 66, 76, 18, 12, "#7a66c2", None, "#6a55ae")
    d.rectangle((X0, 76, X1, Y1), fill="#6a7ac0")
    line(d, "#c8d4ff", X0, 76, X1, 76)
    for y, w in ((80, 6), (84, 4), (89, 7), (94, 3)):
        line(d, "#fff0c0", 58 - w, y, 58 + w, y)
    person(d, 32, 88, "#d95f78")
    poly(d, "#a8694a", 20, 86, 46, 86, 41, 92, 25, 92)
    line(d, "#a5b4ec", 16, 95, 50, 95)
    bubble(d, 34, 54, 48, 64, "#ffffff", -1)


@scene("57981")  # 세대 공존의 기술: 밥상에 둘러앉은 할머니와 손주
def _(d):
    room(d, "#f0c890", "#c9785a", 82)
    window(d, 32, 40, 24, 20, "#c6ebf5", "#a8694a")
    bars(d, 32, 40, 24, 20, "#a8694a")
    bust(d, 24, 86, "#8d6cda", "#eef0f6", "shut", "smile")
    bust(d, 62, 86, "#6fbf5f", "#5c3431", "open", "smile", True)
    d.ellipse((14, 80, 74, 97), fill="#a8694a", outline=INK)
    d.ellipse((16, 80, 72, 93), fill="#d9986a")
    for x, y, c in ((28, 86, "#ffffff"), (58, 86, "#ffffff"), (43, 84, "#e8475f"), (43, 90, "#6fbf5f")):
        oval(d, x, y, 5, 2, c)
    for x in (27, 58):
        steam(d, x, 82)


# ── 읽을 책 없음 ──


@scene("58945")  # 모스크바의 신사: 눈 내리는 돔 지붕과 호텔 창가 신사
def _(d):
    sky(d, "night", 90)
    snow(d, 21, 36)
    for x, h, c in ((20, 24, "#e8475f"), (34, 33, "#46a57c"), (48, 26, "#f6c453")):
        rect(d, x - 5, 92 - h, x + 5, 92, "#c98a7a")
        d.ellipse((x - 7, 78 - h, x + 7, 93 - h), fill=c, outline=INK)
        poly(d, c, x - 3, 80 - h, x, 73 - h, x + 3, 80 - h)
        for k in (-3, 0, 3):
            line(d, "#fff4dc", x + k, 81 - h, x + k, 90 - h)
        rect(d, x - 2, 80, x + 2, 86, "#ffd35c")
    rect(d, 55, 46, 76, 98, "#8b4a5a")
    window(d, 57, 58, 18, 26, "#ffe48a", "#fff4dc")
    d.ellipse((62, 67, 70, 76), fill="#ffd9b0", outline=INK)
    rect(d, 63, 61, 69, 67, INK)
    line(d, INK, 60, 67, 72, 67)
    line(d, INK, 64, 73, 68, 73)
    rect(d, 60, 77, 72, 82, "#1b2440")
    ground(d, 92, "#eef4ff", "#ffffff")


@scene("52011")  # 미래과거시제: 거꾸로 가는 시계를 단 우주선
def _(d):
    sky(d, "wine")
    stars(d, 52, 30, 40, 96)
    poly(d, "#ffb84a", 14, 74, 26, 66, 26, 82)
    poly(d, "#e8573f", 19, 74, 26, 69, 26, 79, o=None)
    poly(d, "#d95f78", 28, 62, 36, 54, 42, 62)
    poly(d, "#d95f78", 28, 86, 36, 94, 42, 86)
    d.rounded_rectangle((26, 60, 60, 88), 6, fill="#eef0f6", outline=INK)
    poly(d, "#d95f78", 59, 62, 75, 74, 59, 86)
    clock(d, 43, 74, 10, (-5, 0), (0, -7))
    d.arc((29, 45, 57, 60), 200, 340, fill="#ffe48a")
    poly(d, "#ffe48a", 27, 47, 33, 47, 29, 53, o=None)


@scene("73618")  # 불타는 작품: 활활 타는 액자를 지켜보는 관객
def _(d):
    room(d, "#54284a", "#3a1f3d", 84)
    d.ellipse((16, 26, 72, 84), fill="#7f3a50")
    rect(d, 22, 36, 66, 72, "#f6c453")
    rect(d, 26, 40, 62, 68, "#c6ebf5")
    hill(d, 40, 70, 13, 11, "#5fa58c")
    d.rectangle((23, 68, 65, 71), fill="#f6c453")
    line(d, INK, 26, 68, 62, 68)
    for x, h in ((26, 22), (36, 30), (47, 26), (57, 34), (65, 20)):
        flame(d, x, 74, h)
    for x, y in ((30, 34), (52, 30), (40, 28), (62, 28)):
        dots(d, "#ffd35c", (x, y), (x + 1, y - 1))
    for x, c in ((26, "#46a5bb"), (43, "#8d6cda"), (60, "#6fbf5f")):
        person(d, x, 95, c, "#33284a")


@scene("34867")  # 모나리자 바이러스: 붉은 미소 초상화와 벌, 손전등 불빛
def _(d):
    room(d, "#2b2a4c", "#1b1a33", 88)
    poly(d, "#8a7a5c", 12, 98, 26, 44, 62, 44, o=None)
    rect(d, 26, 42, 60, 84, "#c48a3d")
    rect(d, 29, 45, 57, 81, "#5f7a5c")
    d.rounded_rectangle((35, 50, 51, 74), 6, fill="#33251f")
    d.ellipse((38, 53, 48, 67), fill="#f0c898")
    dots(d, INK, (41, 59), (45, 59))
    d.arc((40, 60, 46, 65), 20, 160, fill="#e8475f")
    d.rounded_rectangle((33, 69, 53, 80), 3, fill="#4a3a2c")
    for x, y in ((22, 54), (66, 50), (64, 70), (18, 72), (54, 56)):
        d.ellipse((x - 3, y - 2, x + 3, y + 2), fill="#f6c453", outline=INK)
        line(d, INK, x, y - 1, x, y + 1)
        d.ellipse((x - 2, y - 5, x, y - 2), fill="#ffffff")
    poly(d, "#e8475f", 12, 90, 18, 87, 21, 95, 15, 98)


@scene("89809")  # 리빙스턴 씨의 달빛서점: 커다란 달 아래 불 켜진 작은 서점
def _(d):
    sky(d, "night", 92)
    stars(d, 19, 22, 50, 70)
    disc(d, 58, 64, 13, "#fff0c0", "#f6c453")
    for x, y in ((54, 60), (62, 68), (60, 58)):
        disc(d, x, y, 1, "#f3dba0")
    ground(d, 92, "#5a4a6a", INK)
    rect(d, 17, 66, 53, 92, "#a8694a")
    poly(d, "#8b2f4c", 13, 66, 19, 58, 51, 58, 57, 66)
    for i in range(6):
        d.rectangle((17 + i * 6, 67, 22 + i * 6, 70), fill="#d95f78" if i % 2 else "#fff4dc")
    line(d, INK, 17, 71, 53, 71)
    rect(d, 20, 74, 38, 88, "#ffe48a")
    shelf(d, 23, 85, 36, 1, 7)
    rect(d, 42, 74, 50, 92, "#6b4338")
    dots(d, "#f6c453", (48, 84))
    cat(d, 64, 96, "#1b2440", -1)


@scene("22001")  # 은하환담: 은하수를 날아가는 갓 쓴 도깨비와 용
def _(d):
    sky(d, "night")
    for i in range(X0, X1):
        y = 80 - (i - X0) * 0.7
        line(d, "#4a4a90", i, y - 7, i, y + 7)
        line(d, "#6a66b0", i, y - 3, i, y + 3)
    stars(d, 88, 60, 27, 96)
    pts = [(12 + t, 62 + round(9 * math.sin(t / 7))) for t in range(0, 46, 2)]
    for w, c in ((11, INK), (9, "#46a57c"), (3, "#b8e4a2")):
        for x, y in pts:
            d.ellipse((x - w // 2, y - w // 2, x + w // 2, y + w // 2), fill=c)
    d.rounded_rectangle((54, 48, 72, 60), 4, fill="#46a57c", outline=INK)
    dots(d, "#ffffff", (60, 52), (61, 52))
    dots(d, INK, (61, 52))
    line(d, INK, 66, 57, 72, 57)
    for x in (56, 60):
        line(d, "#f6c453", x, 48, x - 3, 42)
    line(d, "#f6c453", 71, 55, 76, 60)
    d.rectangle((33, 47, 39, 55), fill="#e8475f", outline=INK)
    d.ellipse((32, 38, 40, 47), fill="#ffd9b0", outline=INK)
    rect(d, 33, 32, 39, 38, INK)
    line(d, INK, 28, 39, 44, 39)
    planet(d, 22, 86, 6, "#e39a5a", "#ffe7a8")


@scene("70082")  # 우리의 남극 탐험기: 썰매 탄 곰과 펭귄 깃발
def _(d):
    sky(d, "day", 80)
    mountain(d, 22, 82, 20, 26, "#9ccfe4", "#ffffff", "#7ab4d0")
    mountain(d, 60, 82, 22, 20, "#b4dcec", "#ffffff", "#8cc0d8")
    ground(d, 80, "#eef8ff", "#c6e4f2")
    for x, y in ((20, 92), (33, 90)):
        d.ellipse((x - 5, y - 13, x + 5, y + 1), fill="#1b2440", outline=INK)
        d.ellipse((x - 3, y - 9, x + 3, y), fill="#ffffff")
        dots(d, "#ffffff", (x - 1, y - 10), (x + 2, y - 10))
        poly(d, "#f6a43d", x + 3, y - 9, x + 7, y - 8, x + 3, y - 7, o=None)
        line(d, "#f6a43d", x - 3, y + 2, x + 3, y + 2)
    oval(d, 58, 80, 9, 8, "#8a5240")
    disc(d, 59, 69, 7, "#8a5240", INK)
    for s in (-5, 5):
        disc(d, 59 + s, 63, 2, "#8a5240", INK)
    d.ellipse((56, 70, 62, 74), fill="#f0c898")
    dots(d, INK, (56, 68), (62, 68), (59, 71))
    rect(d, 52, 76, 66, 78, "#e8475f")
    line(d, INK, 43, 90, 72, 90, w=2)
    d.arc((66, 82, 76, 91), 270, 90, fill=INK)
    rect(d, 46, 86, 70, 88, "#d9986a")
    line(d, "#8a5240", 38, 85, 46, 87)
    flag(d, 44, 80, 22)


@scene("19834")  # 진짜 그런 책은 없는데요: 난감한 서점 주인과 물음표 손님
def _(d):
    room(d, "#c98a5a", "#8a5240", 82)
    for y in (62, 75):
        shelf(d, 13, y, 72, y, 9)
    bubble(d, 45, 51, 60, 62, "#ffffff", 0)
    d.arc((50, 53, 55, 58), 180, 90, fill="#e8475f")
    dots(d, "#e8475f", (53, 58), (53, 60))
    bust(d, 25, 87, "#46a57c", "#5c3431", "open", "flat")
    d.rectangle((33, 69, 34, 72), fill="#96e4ee", outline="#2f8fa8")
    person(d, 58, 82, "#d95f78", "#f6c453")
    table(d, 84, "#a8694a")
    stack(d, 68, 92, 2, 6)
    rect(d, 40, 86, 52, 92, "#c2cad8")
    d.rectangle((42, 88, 50, 89), fill="#2b3a66")


# ── 이별 뒤 긴 주말 ──


@scene("67445")  # 슬픔의 위로: 비를 맞는 사람 곁에 말없이 앉은 개
def _(d):
    sky(d, "grey", 84)
    cloud(d, 14, 28, 30, "#c2cad8", "#8a96b0")
    cloud(d, 44, 34, 30, "#dfe6f5", "#9aa9cf")
    for i in range(24):
        x, y = X0 + 2 + (i * 19) % 68, 46 + (i * 13) % 36
        line(d, "#d8f6fa", x, y, x - 1, y + 3)
    ground(d, 84, "#6f8f7a", "#4e6a5a")
    d.pieslice((14, 50, 54, 90), 180, 360, fill="#d95f78", outline=INK)
    for x in (24, 44):
        line(d, "#8b2f4c", 34, 51, x, 69)
    line(d, INK, 34, 70, 34, 84)
    bench(d, 36, 95)
    person(d, 28, 90, "#5d6f9e")
    line(d, INK, 30, 90, 33, 94)
    oval(d, 45, 84, 5, 6, "#d9a06a")
    disc(d, 43, 76, 5, "#d9a06a", INK)
    d.ellipse((46, 73, 50, 81), fill="#8a5240", outline=INK)
    dots(d, INK, (41, 75), (38, 77))
    sun(d, 68, 58, 4, "#ffe48a", False)


@scene("91055")  # 애니가 남긴 것: 빈 의자에 걸린 목도리와 창가 화분
def _(d):
    room(d, "#d98a8c", "#8a5240", 88, "#cf7d82")
    window(d, 14, 42, 30, 34, "#ffd9a0", "#fff4dc")
    sun(d, 30, 60, 5, "#ff9f4a", False)
    bars(d, 14, 42, 30, 34, "#fff4dc")
    rect(d, 12, 76, 46, 79, "#fff4dc")
    pot(d, 20, 76)
    rect(d, 53, 56, 55, 96, "#a8694a")
    rect(d, 67, 56, 69, 82, "#a8694a")
    for y in (58, 65):
        rect(d, 53, y, 69, y + 3, "#a8694a")
    rect(d, 50, 81, 71, 84, "#d9986a")
    rect(d, 50, 85, 52, 96, "#a8694a")
    rect(d, 68, 85, 70, 96, "#a8694a")
    d.rectangle((58, 56, 64, 77), fill="#46a5bb", outline=INK)
    for y in (60, 65, 70):
        d.rectangle((59, y, 63, y + 1), fill="#ffe48a")
    for x in (59, 61, 63):
        line(d, "#46a5bb", x, 78, x, 80)
    mug(d, 36, 95, "#ffffff")


@scene("26908")  # 구멍 난 세계: 땅에 난 큰 구멍 가장자리의 아이, 구멍 속 별
def _(d):
    sky(d, "dawn", 68)
    house(d, 20, 68, 14, 9)
    tree(d, 64, 69, 9)
    ground(d, 66, "#8fc78a", "#4e8a4a")
    oval(d, 44, 83, 27, 13, "#6b4338")
    d.ellipse((20, 74, 68, 95), fill="#141c3c")
    stars(d, 26, 12, 78, 91)
    for x, y in ((34, 80), (44, 88), (54, 79), (60, 86), (28, 86)):
        dots(d, "#ffffff", (x, y), (x + 1, y))
    person(d, 41, 73, "#e8475f")
    line(d, INK, 39, 74, 39, 77)
    line(d, INK, 43, 74, 43, 77)
    flower(d, 14, 95, "#ffd35c")


@scene("30580")  # 한 스푼의 시간: 세탁소 앞 로봇 소년과 거품
def _(d):
    room(d, "#f7d0c4", "#9a86a8", 86)
    disc(d, 58, 69, 14, "#ffffff", INK)
    rect(d, 40, 48, 76, 88, "#dfe6f5")
    d.rectangle((41, 49, 75, 54), fill="#46a5bb")
    dots(d, "#ffffff", (68, 51), (72, 51))
    disc(d, 58, 71, 12, "#c2cad8", INK)
    disc(d, 58, 71, 9, "#5fbccf", INK)
    for x, y in ((54, 73), (59, 76), (62, 71)):
        disc(d, x, y, 2, "#ffffff")
    d.rounded_rectangle((18, 78, 32, 93), 3, fill="#d95f78", outline=INK)
    d.rounded_rectangle((16, 60, 34, 77), 5, fill="#eef0f6", outline=INK)
    for x in (21, 28):
        d.rectangle((x, 67, x + 1, 70), fill="#2f8fa8")
    d.arc((22, 68, 28, 74), 20, 160, fill=INK)
    line(d, INK, 25, 60, 25, 55)
    disc(d, 25, 54, 1, "#e8475f")
    line(d, "#c2cad8", 32, 83, 39, 79, w=2)
    line(d, "#8a96b0", 39, 80, 39, 68)
    d.ellipse((36, 62, 42, 69), fill="#c2cad8", outline=INK)
    for x, y, r in ((14, 48, 3), (30, 45, 2), (38, 54, 2)):
        disc(d, x, y, r, "#ffffff", "#96d9e4")


@scene("23541")  # 각본 없음: 빈 무대 위 의자와 바람에 날리는 백지
def _(d):
    room(d, "#3a1f3d", "#a8694a", 84)
    poly(d, "#8a5a6c", 43, Y0, 18, 90, 68, 90, o=None)
    d.ellipse((18, 84, 68, 96), fill="#ffdfa8")
    for s, x in ((1, X0), (-1, X1)):
        for i in range(3):
            d.rectangle(sorted((x + s * i * 4, x + s * (i * 4 + 4)))[0:1] + [Y0] + sorted((x + s * i * 4, x + s * (i * 4 + 4)))[1:] + [92], fill="#d95f78" if i % 2 == 0 else "#b03a54", outline=None)
        line(d, INK, x + s * 12, Y0, x + s * 12, 92)
    rect(d, 36, 64, 38, 92, "#6b4338")
    rect(d, 36, 78, 50, 80, "#8a5240")
    rect(d, 48, 81, 50, 92, "#6b4338")
    for x, y in ((28, 40), (52, 36), (56, 58), (28, 62), (42, 50)):
        poly(d, "#fffaf0", x, y, x + 8, y - 3, x + 10, y + 5, x + 2, y + 8)


@scene("66429")  # 오로라를 따라간 푸트만스 씨: 오로라 아래를 달리는 작은 차
def _(d):
    sky(d, "night", 86)
    stars(d, 64, 18, 50, 80)
    for i in range(X0, X1):
        y = 57 + 5 * math.sin(i / 9)
        line(d, "#6a4a9a", i, y - 6, i, y)
        line(d, "#4fae8a", i, y, i, y + 7)
        line(d, "#a8f8cc", i, y + 7, i, y + 9)
    pine(d, 16, 88, 18, "#2a5a5c", "#1b3f48")
    pine(d, 70, 88, 22, "#2a5a5c", "#1b3f48")
    ground(d, 88, "#dfe9fa", "#ffffff")
    poly(d, "#ffe7a8", 56, 84, 74, 79, 74, 92, o=None)
    d.rounded_rectangle((29, 72, 50, 84), 4, fill="#e8475f", outline=INK)
    rect(d, 24, 80, 57, 89, "#e8475f")
    for x in (32, 41):
        rect(d, x, 75, x + 6, 80, "#96e4ee")
    d.rectangle((54, 82, 56, 84), fill="#ffe48a")
    for x in (31, 49):
        disc(d, x, 90, 3, "#33384f", INK)
    suitcase(d, 40, 71, "#a8694a", 11, 5)


# ── 욱하는 마음 ──


@scene("78197")  # 화에 대하여: 끓는 주전자를 든 고대 철학자 석상
def _(d):
    bands(d, 16, Y1, ("#4a3190", "#5f4ba6", "#7a66c2", "#9a86d8"))
    for x in (12, 66):
        rect(d, x, 34, x + 10, 98, "#d8d0ea")
        rect(d, x - 2, 30, x + 12, 34, "#efe6ff")
        for k in (3, 6):
            line(d, "#a99cc8", x + k, 36, x + k, 97)
    rect(d, 28, 88, 58, 98, "#c0b4dc")
    d.rounded_rectangle((29, 70, 57, 88), 6, fill="#efeaf8", outline=INK)
    line(d, "#b4a8d0", 32, 86, 50, 71)
    line(d, "#b4a8d0", 38, 87, 54, 75)
    d.rounded_rectangle((34, 46, 52, 70), 6, fill="#efeaf8", outline=INK)
    d.rounded_rectangle((34, 59, 52, 76), 5, fill="#cfc4e4", outline=INK)
    for x in (36, 41, 46, 50):
        disc(d, x, 47, 3, "#cfc4e4", INK)
    line(d, INK, 38, 55, 41, 56)
    line(d, INK, 45, 56, 48, 55)
    line(d, INK, 41, 64, 45, 64)
    flame(d, 43, 43, 14)


@scene("79653")  # 감정은 패턴이다: 표정 타일이 되풀이되는 벽지
def _(d):
    d.rectangle((X0, Y0, X1, Y1), fill="#3a2a72")
    for j in range(5):
        for i in range(5):
            k = (i + j) % 4
            x, y = 17 + i * 14, 44 + j * 13
            c = ("#ffe48a", "#96d9e4", "#f08a9a", "#b8e4a2")[k]
            d.rounded_rectangle((x - 6, y - 5, x + 6, y + 6), 3, fill=c, outline=INK)
            dots(d, INK, (x - 3, y - 1), (x + 3, y - 1))
            if k == 2:
                line(d, INK, x - 4, y - 3, x - 2, y - 2)
                line(d, INK, x + 4, y - 3, x + 2, y - 2)
            if k == 3:
                d.rectangle((x - 1, y + 2, x + 1, y + 4), fill=INK)
            else:
                d.arc((x - 3, y if k == 0 else y + 3, x + 3, y + 4 if k == 0 else y + 7), 0 if k == 0 else 180, 180 if k == 0 else 360, fill=INK)


@scene("01736")  # 내가 우울한 건 다 오스트랄로피테쿠스 때문이야: 회사원 그림자가 유인원
def _(d):
    room(d, "#b8a4f0", "#6d52b8", 88)
    d.ellipse((38, 52, 80, 104), fill="#8d74d4")
    d.rounded_rectangle((44, 68, 72, 96), 9, fill="#4a3190")
    d.ellipse((49, 57, 67, 75), fill="#4a3190")
    d.ellipse((52, 66, 64, 76), fill="#5f4ba6")
    for x in (55, 61):
        d.rectangle((x, 64, x + 1, 65), fill="#ffe48a")
    line(d, "#4a3190", 45, 75, 40, 95, w=5)
    line(d, "#4a3190", 71, 75, 75, 95, w=5)
    bust(d, 26, 92, "#33384f", "#5c3431", "open", "sad")
    poly(d, "#e8475f", 25, 83, 28, 83, 28, 92, 25, 92)
    d.rectangle((X0, 95, X1, Y1), fill="#6d52b8")


@scene("21217")  # 두려움의 재발견: 큰 그림자 괴물이 사실은 작은 고양이
def _(d):
    room(d, "#ffd97c", "#8a5240", 86)
    poly(d, "#fff0b8", 16, 84, 74, 40, 74, 86, o=None)
    poly(d, "#4a3190", 42, 86, 40, 60, 44, 46, 50, 56, 60, 56, 66, 46, 70, 60, 70, 86, o=None)
    for x in (48, 60):
        poly(d, "#fff0b8", x, 63, x + 4, 65, x + 3, 67, x, 66, o=None)
    line(d, "#fff0b8", 49, 74, 52, 77, 55, 74, 58, 77, 61, 74)
    cat(d, 34, 92, "#e8973f", 1)
    rect(d, 12, 86, 20, 91, "#46a5bb")
    poly(d, "#f6c453", 20, 85, 24, 83, 24, 94, 20, 92)


@scene("92772")  # 말의 품격: 말풍선에서 피어나는 난초와 찻잔
def _(d):
    room(d, "#cdbcf0", "#6b4a8a", 86)
    bubble(d, 16, 34, 70, 70, "#ffffff", -2)
    for x0, y0, x1, y1 in ((43, 66, 28, 46), (43, 66, 35, 41), (43, 66, 58, 50), (43, 66, 52, 42)):
        line(d, "#4e8a4a", x0, y0, x1, y1, w=2)
    for x, y in ((35, 42), (53, 43), (59, 51)):
        for u, v in ((-2, 0), (2, 0), (0, -2), (0, 2)):
            disc(d, x + u, y + v, 1, "#c08af0")
        dots(d, "#ffe48a", (x, y))
    rect(d, 37, 63, 49, 68, "#96b4d8")
    cup(d, 30, 95, "#d8f0e4", "#a8c46a")
    steam(d, 28, 78)
    person(d, 62, 96, "#4a3190", "#33284a")


@scene("50548")  # 출근길 심리학: 지하철 손잡이를 잡은 사람과 머리 위 고요한 물결
def _(d):
    room(d, "#c2cad8", "#6f7c98", 90)
    rect(d, 13, 50, 38, 72, "#1d2850")
    rect(d, 50, 50, 75, 72, "#1d2850")
    for x, y in ((18, 56), (28, 62), (56, 58), (68, 64), (62, 54)):
        d.rectangle((x, y, x + 5, y + 1), fill="#ffd35c")
    line(d, "#f6c453", X0, 45, X1, 45, w=2)
    for x in (20, 33, 55, 68):
        line(d, INK, x, 46, x, 52)
        d.arc((x - 4, 51, x + 4, 59), 0, 360, fill="#ffffff", width=2)
    bust(d, 44, 94, "#8d6cda", "#33384f", "shut", "smile")
    line(d, "#8d6cda", 34, 84, 33, 62, w=4)
    d.ellipse((30, 56, 36, 62), fill="#ffd9b0", outline=INK)
    rect(d, X0, 80, 28, 90, "#d95f78")
    rect(d, 60, 80, X1, 90, "#d95f78")


@scene("43043")  # 뭐든지, 호르몬!: 비커 속에서 춤추는 색색 방울들
def _(d):
    bands(d, 16, Y1, ("#efe0ff", "#dccbff", "#c8b4f4"))
    table(d, 90, "#6d52b8", "#8d6cda", "#4a3190")
    poly(d, "#ffffff", 30, 42, 54, 42, 54, 56, 70, 92, 14, 92, 30, 56)
    poly(d, "#ffc4d4", 26, 66, 58, 66, 69, 91, 15, 91, o=None)
    rect(d, 28, 40, 56, 44, "#d8f6fa")
    for x, y, r, c, m in ((28, 82, 6, "#ffe48a", 1), (44, 75, 6, "#96d9e4", 0), (57, 84, 6, "#e8475f", 2), (42, 88, 3, "#8d6cda", 3)):
        disc(d, x, y, r, c, INK)
        dots(d, INK, (x - 2, y - 1), (x + 2, y - 1))
        if m == 1:
            d.arc((x - 2, y - 1, x + 2, y + 3), 0, 180, fill=INK)
        elif m == 0:
            d.arc((x - 2, y + 2, x + 2, y + 5), 180, 360, fill=INK)
        elif m == 2:
            line(d, INK, x - 2, y + 3, x + 2, y + 3)
            line(d, INK, x - 3, y - 3, x - 1, y - 2)
            line(d, INK, x + 3, y - 3, x + 1, y - 2)
    for x, y in ((38, 60), (47, 54), (42, 49), (66, 50), (18, 56), (22, 48)):
        disc(d, x, y, 2, "#ffffff", "#c08af0")


@scene("41577")  # 뇌는 어떻게 나를 조종하는가: 반반 색 뇌에 매달린 꼭두각시
def _(d):
    bands(d, 16, Y1, ("#33255f", "#4a3190", "#5f4ba6"))
    brain(d, 43, 66, 12, "#f08a9a", "#96d9e4")
    for x, a, b in ((34, 36, 86), (43, 43, 82), (52, 50, 86)):
        line(d, "#efe6ff", x, 75, a, b)
    ground(d, 95, "#241a4d", INK)
    person(d, 43, 95, "#f6c453")
    line(d, "#ffd9b0", 40, 89, 36, 86)
    line(d, "#ffd9b0", 46, 89, 50, 86)
    for x, y, r in ((18, 62, 4), (18, 74, 3)):
        gear(d, x, y, r, "#f08a9a")
    for x, y in ((66, 60), (70, 68), (64, 76)):
        disc(d, x, y, 2, "#96d9e4", INK)


# ── 번아웃 경고등 ──


@scene("12699")  # 월요일의 심리학: 달력 월요일 칸을 들어 올리는 역도 선수
def _(d):
    sky(d, "violet", 88)
    ground(d, 88, "#4a3190", INK)
    line(d, INK, 14, 64, 74, 64, w=2)
    for x in (16, 60):
        rect(d, x, 56, x + 11, 73, "#fffaf0")
        rect(d, x, 56, x + 11, 60, "#e8475f")
        line(d, INK, x + 3, 64, x + 8, 64)
        line(d, INK, x + 3, 69, x + 8, 69)
        line(d, INK, x + 3, 64, x + 3, 69)
        line(d, INK, x + 8, 64, x + 8, 69)
    d.rounded_rectangle((36, 77, 51, 90), 3, fill="#f6c453", outline=INK)
    line(d, "#ffd9b0", 37, 80, 33, 65, w=3)
    line(d, "#ffd9b0", 50, 80, 54, 65, w=3)
    d.ellipse((37, 65, 50, 78), fill="#ffd9b0", outline=INK)
    d.pieslice((36, 63, 51, 77), 180, 360, fill="#5c3431", outline=INK)
    dots(d, INK, (41, 72), (46, 72))
    line(d, INK, 42, 75, 45, 75)
    for x in (37, 47):
        rect(d, x, 90, x + 3, 95, "#5d6f9e")


@scene("28067")  # 일터에 관한 낯선 시선: 사무실을 들여다보는 커다란 눈
def _(d):
    room(d, "#5f5cae", "#33255f", 86)
    rect(d, 14, 34, 74, 66, "#8a96b0")
    d.rectangle((17, 37, 71, 63), fill="#ffe0c0")
    d.ellipse((20, 39, 68, 62), fill="#ffffff", outline=INK)
    disc(d, 44, 50, 9, "#46a5bb", INK)
    disc(d, 44, 50, 4, INK)
    d.rectangle((46, 46, 48, 48), fill="#ffffff")
    for x in (26, 35, 53, 62):
        line(d, INK, x, 40, x + (-2 if x < 44 else 2), 37)
    for x, c in ((24, "#d95f78"), (46, "#f6c453"), (66, "#6fbf5f")):
        person(d, x, 90, c)
        rect(d, x - 9, 86, x + 7, 89, "#d9986a")
        rect(d, x - 8, 79, x - 3, 85, "#c2cad8")
        line(d, INK, x - 8, 90, x - 8, 95)
        line(d, INK, x + 6, 90, x + 6, 95)


@scene("38294")  # 숲속의 자본주의자: 숲속 오두막과 갓 구운 빵, 동전이 열린 나무
def _(d):
    sky(d, "mint", 82)
    for x, y, h in ((13, 82, 36), (25, 82, 28), (74, 82, 34)):
        pine(d, x, y, h, "#4e9a7a", "#2f6f58")
    ground(d, 80, "#7ab86a", "#4e8a4a")
    house(d, 38, 84, 24, 15, "#c98a5a", "#6b4338")
    steam(d, 47, 52)
    tree(d, 64, 86, 11)
    for x, y in ((58, 68), (66, 65), (69, 73), (62, 75)):
        disc(d, x, y, 2, "#ffd35c", "#c9722a")
    d.rounded_rectangle((18, 89, 34, 96), 3, fill="#e0a05a", outline=INK)
    for x in (22, 26, 30):
        line(d, "#a8694a", x, 90, x - 1, 93)
    person(d, 46, 95, "#d95f78")


@scene("54780")  # 꼬닥꼬닥 걸어가는 이 길처럼: 돌담길과 조랑말, 바다가 보이는 올레길
def _(d):
    sky(d, "day", 72)
    hill(d, 26, 74, 22, 12, "#8fb87a")
    d.rectangle((X0, 70, X1, 76), fill="#2f8fa8")
    line(d, "#d8f6fa", X0, 70, X1, 70)
    ground(d, 76, "#a9cf6a", "#6f9a4a")
    poly(d, "#f3dfb4", 60, 76, 64, 76, 50, 84, 62, 98, 34, 98, 40, 84, o=None)
    for i in range(6):
        for j in range(2):
            d.ellipse((X0 + i * 5 - j * 2, 80 + j * 4, X0 + 5 + i * 5 - j * 2, 84 + j * 4), fill="#5b6070", outline=INK)
    # 조랑말
    d.ellipse((56, 76, 71, 85), fill="#a8694a", outline=INK)
    poly(d, "#a8694a", 57, 79, 52, 70, 56, 68, 61, 77)
    d.rounded_rectangle((48, 67, 56, 72), 2, fill="#a8694a", outline=INK)
    dots(d, INK, (52, 69))
    line(d, "#5c3431", 56, 68, 60, 76, w=2)
    line(d, "#5c3431", 71, 79, 74, 84, w=2)
    for x in (58, 67):
        rect(d, x, 84, x + 2, 91, "#a8694a")
    person(d, 44, 95, "#f08a5a")


@scene("24340")  # 나답게 산다는 것: 똑같은 물고기 떼를 거슬러 헤엄치는 한 마리
def _(d):
    sky(d, "teal")
    for i in range(7):
        x, y = 18 + i * 9, 34 + (i * 11) % 9
        line(d, "#3f8fa8", x, y, x - 10, Y1)

    def fish(x, y, c, s):
        poly(d, c, x - s * 6, y, x - s * 11, y - 4, x - s * 11, y + 4)
        oval(d, x, y, 7, 4, c)
        dots(d, INK, (x + s * 4, y - 1))
        dots(d, "#ffffff", (x, y - 2))

    for x, y in ((24, 47), (46, 44), (66, 50), (22, 78), (44, 88), (66, 80), (24, 92), (68, 93)):
        fish(x, y, "#8ab4c8", -1)
    fish(42, 64, "#ffb84a", 1)
    for x, y, r in ((58, 62, 2), (63, 58, 1), (61, 67, 1)):
        disc(d, x, y, r, None, "#d8f6fa")


@scene("25063")  # 철학을 낳은 위대한 질문들: 물음표 모양 섬을 올려다보는 부엉이
def _(d):
    sky(d, "night", 92)
    stars(d, 25, 24, 50, 88)
    d.arc((44, 52, 68, 74), 160, 80, fill="#ffe7a8", width=5)
    line(d, "#ffe7a8", 58, 72, 58, 80, w=5)
    disc(d, 58, 88, 3, "#ffe7a8")
    ground(d, 94, "#241a4d", INK)
    line(d, INK, X0, 88, 40, 91, w=4)
    line(d, "#8a5240", X0, 88, 40, 91, w=2)
    d.ellipse((16, 64, 36, 89), fill="#a8694a", outline=INK)
    d.ellipse((20, 74, 32, 88), fill="#f0d0a0")
    for s in (-1, 1):
        poly(d, "#a8694a", 26 + s * 9, 60, 26 + s * 9, 67, 26 + s * 4, 65)
        disc(d, 26 + s * 4, 69, 4, "#ffffff", INK)
        disc(d, 27 + s * 4, 68, 1, INK)
    poly(d, "#f6c453", 24, 72, 28, 72, 26, 76)
    for x, y in ((22, 80), (26, 82), (30, 80), (26, 78)):
        dots(d, "#a8694a", (x, y), (x + 1, y))


# ── 나이 앞자리 ──


@scene("12506")  # 어른답게 삽시다: 흔들의자에 앉아 책 읽는 노인과 큰 나무
def _(d):
    sky(d, "gold", 86)
    ground(d, 86, "#a9cf6a", "#6f9a4a")
    tree(d, 60, 90, 17, "#8fc78a", "#4e8a4a", 28)
    d.arc((14, 76, 46, 97), 20, 160, fill="#6b4338", width=2)
    rect(d, 16, 66, 18, 90, "#8a5240")
    rect(d, 17, 85, 38, 88, "#8a5240")
    d.rounded_rectangle((19, 72, 32, 86), 3, fill="#8d6cda", outline=INK)
    d.ellipse((19, 57, 33, 72), fill="#ffd9b0", outline=INK)
    d.pieslice((18, 56, 34, 71), 160, 320, fill="#eef0f6", outline=INK)
    dots(d, INK, (28, 64))
    d.rectangle((26, 67, 32, 71), fill="#eef0f6")
    line(d, "#5d6f9e", 31, 84, 40, 84, 40, 93, w=3)
    poly(d, "#fffaf0", 33, 76, 41, 72, 43, 78, 35, 82)
    line(d, INK, 38, 74, 40, 80)


@scene("09415")  # 백살까지 유쾌하게 나이 드는 법: 스케이트보드 타는 할아버지
def _(d):
    sky(d, "day", 86)
    cloud(d, 52, 55, 22, "#ffffff", "#c6ebf5")
    ground(d, 88, "#c2cad8", INK)
    poly(d, "#9aa9cf", X0, 88, 30, 88, X0, 76)
    for y in (74, 80, 86):
        line(d, "#ffffff", 12, y, 22, y)
    rect(d, 32, 89, 60, 91, "#e8475f")
    for x in (36, 56):
        disc(d, x, 94, 2, "#33384f", INK)
    line(d, "#5d6f9e", 44, 81, 38, 88, w=3)
    line(d, "#5d6f9e", 48, 81, 54, 88, w=3)
    d.rounded_rectangle((40, 71, 52, 82), 3, fill="#f6c453", outline=INK)
    line(d, "#ffd9b0", 40, 74, 30, 70, w=2)
    line(d, "#ffd9b0", 52, 74, 62, 78, w=2)
    d.ellipse((40, 58, 53, 71), fill="#ffd9b0", outline=INK)
    d.pieslice((39, 55, 54, 70), 180, 360, fill="#e8475f", outline=INK)
    line(d, INK, 50, 62, 57, 62)
    for x in (43, 49):
        d.rectangle((x - 1, 64, x + 1, 65), fill=INK)
    d.rectangle((43, 68, 50, 71), fill="#ffffff", outline=INK)


@scene("65105")  # 땡큐, 내 인생의 터닝포인트: 유턴 화살표 길을 도는 자전거
def _(d):
    sky(d, "dawn", 72)
    sun(d, 60, 62, 6)
    ground(d, 72, "#8fc78a", "#4e8a4a")
    d.arc((14, 74, 58, 112), 180, 360, fill="#5d6f9e", width=11)
    d.arc((19, 79, 53, 107), 180, 360, fill="#ffffff")
    poly(d, "#5d6f9e", 44, 92, 64, 92, 54, 99, o=None)
    for x in (26, 38):
        d.arc((x - 5, 72, x + 5, 82), 0, 360, fill=INK, width=2)
    line(d, "#e8475f", 26, 77, 30, 70, 37, 70, 38, 77)
    line(d, "#e8475f", 30, 70, 33, 77, 37, 70)
    d.rectangle((29, 60, 33, 68), fill="#46a5bb", outline=INK)
    d.ellipse((29, 52, 36, 60), fill="#ffd9b0", outline=INK)
    line(d, "#5c3431", 29, 53, 35, 53, w=2)
    line(d, "#ffd9b0", 33, 63, 38, 68)
    signpost(d, 69, 96)


@scene("64085")  # 일생에 한 번 내게 물어야 할 것들: 우물에 비친 나와 밤하늘
def _(d):
    sky(d, "night", 84)
    stars(d, 64, 26, 50, 78)
    moon(d, 66, 60, 5, "#2a3868")
    ground(d, 82, "#3f5a5c", "#6a8a7c")
    d.rectangle((26, 80, 62, 94), fill="#8a96b0", outline=INK)
    for y in (84, 89):
        line(d, "#5d6f9e", 27, y, 61, y)
    for x, y in ((34, 85), (46, 85), (56, 85), (40, 90), (52, 90)):
        line(d, "#5d6f9e", x, y, x, y + 4)
    oval(d, 44, 80, 19, 6, "#c2cad8")
    oval(d, 44, 80, 15, 4, "#46a5dd")
    disc(d, 45, 80, 3, "#ffd9b0")
    line(d, "#5c3431", 43, 82, 47, 82)
    for x in (28, 60):
        line(d, INK, x, 57, x, 76, w=3)
        line(d, "#8a5240", x, 57, x, 76)
    poly(d, "#8d6cda", 22, 59, 44, 50, 66, 59)
    line(d, "#fff4dc", 52, 59, 52, 68)
    rect(d, 49, 68, 55, 73, "#a8694a")
    person(d, 18, 94, "#e8475f")


@scene("56230")  # 오전을 사는 이에게 오후도 미래다: 아침 해와 저녁 해를 잇는 언덕 산책
def _(d):
    for x in range(X0, X1 + 1):
        t = (x - X0) / 70
        a, b = (255, 224, 150), (226, 110, 110)
        line(d, tuple(round(a[k] + (b[k] - a[k]) * t) for k in range(3)), x, 16, x, 92)
    d.arc((16, 60, 72, 110), 180, 360, fill="#fff4dc")
    sun(d, 20, 72, 5, "#ffc84a", False)
    sun(d, 44, 60, 5, "#ffe48a", False)
    sun(d, 68, 72, 6, "#e8573f", False)
    hill(d, 44, 100, 46, 14, "#8d6cda")
    hill(d, 20, 102, 30, 12, "#6d52b8")
    person(d, 37, 88, "#46a5bb", "#c2cad8")
    line(d, INK, 41, 81, 41, 88)
    person(d, 52, 88, "#f6c453")


# ── 여행 못 간 지 ──


@scene("10144")  # 행복이 번지는 곳 크로아티아: 붉은 지붕 성곽 마을과 푸른 바다
def _(d):
    sky(d, "day", 84)
    sun(d, 20, 62, 4)
    sea(d, 84, "#2f9ab8", "#d8f6fa")
    poly(d, "#d8c8a8", 28, 84, 32, 74, X1, 74, X1, 92, 34, 92)
    for x in range(34, X1, 6):
        rect(d, x, 72, x + 3, 75, "#d8c8a8")
    rect(d, 30, 64, 37, 88, "#e8dcc0")
    rect(d, 29, 61, 38, 65, "#e8dcc0")
    for x, y, w in ((46, 74, 11), (58, 71, 12), (69, 74, 12), (50, 65, 10)):
        rect(d, x - w // 2, y - 7, x + w // 2, y, "#fff4dc")
        poly(d, "#e8673f", x - w // 2 - 1, y - 7, x, y - 12, x + w // 2 + 1, y - 7)
        d.rectangle((x - 1, y - 5, x + 1, y - 3), fill="#5d6f9e")
    rect(d, 65, 52, 71, 67, "#fff4dc")
    poly(d, "#e8673f", 64, 53, 68, 47, 72, 53)
    boat(d, 20, 95, "#ffffff", "#ffffff", "#e8475f")


@scene("58703")  # 여행과 독서: 펼친 책을 돛으로 단 배
def _(d):
    sky(d, "dawn", 80)
    sun(d, 62, 42, 7)
    cloud(d, 12, 34, 24, "#ffffff", "#f7c4b0")
    for x, y in ((18, 58), (26, 54), (70, 60)):
        gull(d, x, y)
    sea(d, 82)
    line(d, INK, 42, 40, 42, 84, w=2)
    poly(d, "#ffffff", 40, 44, 20, 48, 20, 74, 40, 78)
    poly(d, "#fff4dc", 44, 44, 64, 48, 64, 74, 44, 78)
    for i in range(5):
        line(d, "#b9a58a", 24, 54 + i * 4, 37, 52 + i * 5)
        line(d, "#b9a58a", 47, 52 + i * 5, 60 - i % 2 * 5, 54 + i * 4)
    poly(d, "#d95f78", 16, 82, 70, 82, 62, 92, 26, 92)
    line(d, "#ffffff", 20, 85, 66, 85)
    line(d, "#d8f6fa", 14, 93, 72, 93)


@scene("94311")  # 안나푸르나에서 밀크티를 마시다: 설산과 룽다 깃발, 김 나는 밀크티
def _(d):
    sky(d, "day", 90)
    mountain(d, 24, 92, 26, 36, "#7a8cc0", "#ffffff", "#5f72a8")
    mountain(d, 60, 92, 26, 30, "#93a4d4", "#ffffff", "#7486ba")
    d.arc((X0 - 10, 30, X1 + 10, 66), 20, 160, fill="#fff4dc")
    for i, x in enumerate(range(14, 76, 9)):
        y = round(48 + 18 * math.sqrt(max(0, 1 - ((x - 44) / 45) ** 2)))
        rect(d, x, y, x + 5, y + 5, ("#46a5dd", "#ffffff", "#e8475f", "#6fbf5f", "#f6c453")[i % 5])
    table(d, 90, "#a8694a")
    poly(d, "#d8f6fa", 36, 76, 52, 76, 49, 94, 39, 94)
    poly(d, "#d9a06a", 37, 80, 51, 80, 49, 93, 39, 93, o=None)
    line(d, "#f3dfb4", 37, 79, 51, 79)
    steam(d, 41, 73)
    steam(d, 47, 72)


@scene("50138")  # 여행자의 미술관: 풍경이 이어지는 액자 속으로 들어가는 여행자
def _(d):
    room(d, "#e8e0d0", "#a8694a", 86)
    rect(d, 24, 40, 74, 86, "#f6c453")
    rect(d, 28, 44, 70, 86, "#8fd3ea")
    d.rectangle((29, 56, 69, 70), fill="#c6ebf5")
    mountain(d, 56, 72, 13, 16, "#7a8cc0")
    d.rectangle((29, 70, 69, 85), fill="#6fbf5f")
    poly(d, "#f3dfb4", 52, 70, 55, 70, 50, 86, 34, 86, o=None)
    pine(d, 64, 80, 18)
    cloud(d, 31, 47, 14, "#ffffff", "#c6ebf5")
    poly(d, "#f3dfb4", 34, 87, 50, 87, 46, 98, 18, 98, o=None)
    person(d, 34, 95, "#e8475f")
    suitcase(d, 25, 95, "#46a5bb", 9, 7)
    rect(d, 13, 60, 20, 66, "#ffffff")


@scene("10638")  # 맛의 천재: 피자 조각 든 요리사와 피사의 탑
def _(d):
    sky(d, "day", 86)
    cloud(d, 12, 36, 22, "#ffffff", "#c6ebf5")
    ground(d, 86, "#8fc78a", "#4e8a4a")
    for i in range(6):
        x, y = 58 + i * 1, 86 - i * 8
        rect(d, x, y - 8, x + 14, y, "#fff4dc")
        for k in (3, 7, 11):
            d.rectangle((x + k, y - 6, x + k + 1, y - 1), fill="#c9b490")
    rect(d, 66, 32, 76, 38, "#fff4dc")
    bust(d, 32, 92, "#ffffff", "#5c3431", "shut", "smile")
    d.rounded_rectangle((22, 45, 42, 58), 5, fill="#ffffff", outline=INK)
    rect(d, 24, 56, 40, 62, "#ffffff")
    line(d, "#5c3431", 27, 75, 31, 74)
    line(d, "#5c3431", 33, 74, 37, 75)
    poly(d, "#e8475f", 29, 82, 32, 84, 35, 82, 35, 87, 32, 85, 29, 87)
    poly(d, "#ffd35c", 46, 78, 56, 82, 42, 95)
    line(d, "#c9722a", 46, 77, 57, 81, w=3)
    for x, y in ((49, 83), (47, 88)):
        disc(d, x, y, 1, "#e8475f")
    d.rectangle((X0, 97, X1, Y1), fill="#4e8a4a")


@scene("02013")  # 지리 레시피: 접시 위에 담긴 세계 지도와 포크, 나이프
def _(d):
    d.rectangle((X0, Y0, X1, Y1), fill="#e8755f")
    for x in range(X0, X1, 12):
        for y in range(20, Y1, 12):
            d.rectangle((x, y, x + 5, y + 5), fill="#f4a08a")
            d.rectangle((x + 6, y + 6, min(x + 11, X1), y + 11), fill="#f4a08a")
    disc(d, 43, 62, 25, "#ffffff", INK)
    disc(d, 43, 62, 19, "#8fd3ea", "#c2cad8")
    for p in ((30, 50, 40, 48, 38, 57, 34, 62, 30, 57), (36, 64, 41, 66, 38, 76, 35, 70), (45, 49, 57, 50, 60, 59, 52, 60, 48, 56), (47, 59, 53, 62, 50, 73, 46, 67), (55, 68, 60, 67, 59, 72)):
        d.polygon(list(zip(p[::2], p[1::2])), fill="#6fbf5f", outline="#4e8a4a")
    for x, y in ((35, 53), (52, 55), (50, 66)):
        disc(d, x, y, 1, "#e8475f")
    fork(d, 14, 88, 46)
    line(d, INK, 74, 44, 74, 88, w=4)
    line(d, "#dfe6f5", 74, 45, 74, 70, w=2)
    line(d, "#a8694a", 74, 71, 74, 87, w=2)


@scene("96578")  # 한국/정원/기행: 연못 위 정자와 소나무
def _(d):
    sky(d, "mint", 78)
    mountain(d, 22, 78, 22, 20, "#8fbcae", None, "#7aa898")
    mountain(d, 62, 78, 22, 16, "#a4ccbc", None, "#8fbcae")
    ground(d, 76, "#8fc78a", "#4e8a4a")
    d.ellipse((10, 80, 74, 102), fill="#5fbccf", outline="#2f8fa8")
    for x, y in ((20, 90), (32, 95), (62, 93)):
        d.ellipse((x - 4, y - 1, x + 4, y + 2), fill="#6fbf5f")
        dots(d, "#ffb0c0", (x, y - 1), (x + 1, y - 2), (x - 1, y - 2))
    for x in (34, 57):
        rect(d, x, 64, x + 2, 86, "#a8523a")
    rect(d, 32, 76, 61, 79, "#a8694a")
    for x in range(36, 58, 4):
        line(d, "#a8523a", x, 70, x, 75)
    line(d, "#a8523a", 36, 70, 57, 70)
    poly(d, "#4a5a7c", 26, 64, 36, 54, 57, 54, 67, 64)
    line(d, "#7a8cb0", 34, 57, 59, 57)
    rect(d, 34, 52, 59, 54, "#33406e")
    line(d, INK, 15, 82, 18, 70, 14, 62, w=4)
    line(d, "#a8694a", 15, 82, 18, 70, 14, 62, w=2)
    for x, y in ((14, 58), (22, 63), (12, 67)):
        d.ellipse((x - 7, y - 4, x + 7, y + 3), fill="#2f7a5c", outline="#1f5745")


@scene("93553")  # 파리의 열두 풍경: 철탑과 카페 차양, 노을
def _(d):
    sky(d, "rose", 88)
    sun(d, 64, 56, 7, "#ffb84a", False)
    for x, h in ((10, 16), (20, 20), (62, 18), (70, 22)):
        rect(d, x, 88 - h, x + 9, 88, "#c9a0a8")
        poly(d, "#7a86a8", x - 1, 88 - h, x + 2, 83 - h, x + 7, 83 - h, x + 10, 88 - h)
    ground(d, 88, "#d8c8b8", INK)
    poly(d, "#6b4a5c", 42, 40, 44, 40, 47, 62, 58, 89, 51, 89, 43, 76, 35, 89, 28, 89, 39, 62)
    for y in (62, 74):
        rect(d, 38 - (y - 62) // 4, y, 48 + (y - 62) // 4, y + 2, "#8a6a7c")
    for y in (66, 70, 54, 58):
        line(d, "#a88a9c", 42, y, 44, y + 2)
    poly(d, "#e8475f", 10, 76, 30, 76, 33, 82, 8, 82)
    for x in (14, 21, 28):
        d.rectangle((x, 77, x + 2, 81), fill="#fff4dc")
    line(d, INK, 13, 82, 13, 94)
    oval(d, 23, 89, 6, 2, "#ffffff")
    line(d, INK, 23, 91, 23, 96)
    mug(d, 22, 89, "#ffffff", False)
    person(d, 62, 96, "#46a5bb")


# ── 호기심 ──


@scene("66059")  # 과학을 안다는 것: 현미경과 그 위로 떠오른 별과 세포
def _(d):
    sky(d, "teal", 88)
    disc(d, 58, 58, 16, "#d8f6fa", INK)
    disc(d, 58, 58, 14, "#1d2850")
    stars(d, 66, 8, 48, 68)
    planet(d, 55, 55, 4, "#e39a5a", "#ffe7a8")
    d.ellipse((57, 60, 69, 69), fill="#f4b0c0", outline="#d95f78")
    disc(d, 63, 65, 2, "#d95f78")
    table(d, 88)
    rect(d, 14, 85, 40, 89, "#33406e")
    d.arc((14, 54, 44, 88), 280, 80, fill="#33406e", width=4)
    poly(d, "#eef0f6", 20, 51, 27, 47, 36, 66, 29, 70)
    poly(d, "#33406e", 18, 46, 25, 42, 28, 48, 21, 52)
    poly(d, "#c2cad8", 31, 70, 36, 67, 38, 72, 34, 74)
    rect(d, 24, 77, 42, 79, "#c2cad8")
    d.rectangle((30, 75, 38, 76), fill="#6fbf5f")
    disc(d, 17, 78, 2, "#f6c453", INK)


@scene("89068")  # 경이로운 수 이야기: 숫자 나무와 해바라기 나선
def _(d):
    sky(d, "day", 90)
    ground(d, 90, "#6fbf5f", "#4e8a4a")
    line(d, "#4e8a4a", 43, 80, 43, 92, w=3)
    for s in (-1, 1):
        d.ellipse(sorted((43, 43 + s * 13))[0:1] + [84] + sorted((43, 43 + s * 13))[1:] + [90], fill="#6fbf5f", outline="#4e8a4a")
    for i in range(18):
        a = i * math.pi / 9
        x, y = 43 + 17 * math.cos(a), 64 + 17 * math.sin(a)
        disc(d, x, y, 4, "#ffd35c", "#c9722a")
    disc(d, 43, 64, 14, "#8a5240", INK)
    for i in range(1, 70):
        a, r = i * 2.39996, 1.5 * math.sqrt(i)
        dots(d, "#ffe7a8" if i % 3 else "#e8973f", (round(43 + r * math.cos(a)), round(64 + r * math.sin(a))))
    for x, y, n in ((14, 46, 1), (66, 45, 2), (12, 70, 3), (68, 72, 7)):
        rect(d, x, y, x + 8, y + 10, ("#d95f78", "#46a5bb", "#8d6cda", "#f08a5a")[n % 4])
        w = "#ffffff"
        if n == 1:
            line(d, w, x + 4, y + 2, x + 4, y + 8)
        elif n == 2:
            line(d, w, x + 2, y + 2, x + 6, y + 2, x + 6, y + 5, x + 2, y + 5, x + 2, y + 8, x + 6, y + 8)
        elif n == 3:
            line(d, w, x + 2, y + 2, x + 6, y + 2, x + 6, y + 8, x + 2, y + 8)
            line(d, w, x + 3, y + 5, x + 6, y + 5)
        else:
            line(d, w, x + 2, y + 2, x + 6, y + 2, x + 4, y + 8)


@scene("57837")  # 일상, 과학다반사: 무지개를 만드는 비눗방울 설거지
def _(d):
    room(d, "#b8e4d2", "#5fa58c", 82)
    for y in range(44, 82, 8):
        line(d, "#9fd4be", X0, y, X1, y)
    for x in range(15, X1, 10):
        line(d, "#9fd4be", x, 38, x, 82)
    rect(d, 12, 78, 74, 98, "#dfe6f5")
    d.rectangle((16, 81, 70, 90), fill="#8fd3ea", outline=INK)
    d.arc((52, 56, 68, 74), 180, 360, fill=INK, width=4)
    d.arc((53, 57, 67, 73), 180, 360, fill="#c2cad8", width=2)
    rect(d, 65, 65, 68, 80, "#c2cad8")
    line(d, "#46a5dd", 54, 67, 54, 82, w=2)
    for x in (24, 33):
        d.ellipse((x - 9, 68, x + 9, 86), fill="#ffffff", outline=INK)
        d.arc((x - 6, 71, x + 6, 83), 0, 360, fill="#96d9e4")
    d.rectangle((17, 84, 69, 89), fill="#8fd3ea")
    for x, y, r in ((22, 84, 4), (30, 86, 3), (39, 83, 5), (47, 86, 3), (62, 86, 3), (28, 56, 6), (42, 48, 4), (18, 46, 3), (43, 64, 3)):
        disc(d, x, y, r, "#effcff", "#46a5bb")
        if r > 3:
            d.arc((x - r + 2, y - r + 2, x + r - 2, y + r - 2), 180, 270, fill="#f08a9a")
            d.arc((x - r + 2, y - r + 2, x + r - 2, y + r - 2), 0, 90, fill="#ffd35c")


@scene("24670")  # 과학이 필요한 시간: 빅뱅과 우주선, 여러 개의 우주 방울
def _(d):
    sky(d, "night")
    stars(d, 70, 26, 42, 96)
    for r, c in ((17, "#5a3a8a"), (13, "#a34f9e"), (9, "#f08a5a"), (5, "#ffe48a"), (2, "#ffffff")):
        disc(d, 32, 72, r, c)
    for a in range(12):
        u, v = math.cos(a * math.pi / 6), math.sin(a * math.pi / 6)
        line(d, "#ffe48a", 32 + 14 * u, 72 + 14 * v, 32 + (20 + a % 2 * 4) * u, 72 + (20 + a % 2 * 4) * v)
    for x, y, r, c in ((64, 54, 8, "#2f8fa8"), (68, 88, 6, "#8d6cda"), (16, 48, 5, "#46a57c")):
        disc(d, x, y, r, c, "#d8f6fa")
        dots(d, "#ffffff", (x - 2, y - 2), (x + 2, y + 1), (x, y + 3))
    poly(d, "#eef0f6", 52, 76, 60, 68, 63, 71, 55, 79)
    poly(d, "#e8475f", 60, 68, 66, 65, 63, 71)
    poly(d, "#f6c453", 52, 76, 55, 79, 47, 84)


@scene("50486")  # 침대에서 읽는 과학: 침대 위로 떠오르는 원자와 로켓
def _(d):
    room(d, "#1d3f68", "#54466c", 90)
    stars(d, 54, 12, 40, 66)
    rect(d, 12, 66, 15, 96, "#a8694a")
    rect(d, 72, 76, 75, 96, "#a8694a")
    rect(d, 15, 82, 72, 92, "#d9986a")
    d.rounded_rectangle((16, 70, 28, 83), 3, fill="#ffffff", outline=INK)
    d.ellipse((22, 66, 34, 79), fill="#ffd9b0", outline=INK)
    d.pieslice((21, 64, 35, 78), 160, 330, fill="#5c3431", outline=INK)
    dots(d, INK, (30, 73))
    poly(d, "#46a5bb", 31, 79, 38, 74, 70, 77, 72, 86, 31, 86)
    for x in (42, 52, 62):
        disc(d, x, 81, 1, "#ffe48a")
    poly(d, "#e8475f", 38, 66, 46, 63, 48, 72, 40, 75)
    line(d, "#ffffff", 39, 67, 41, 74)
    for t in range(48):
        a = t * math.pi / 24
        dots(d, "#96e4ee", (round(60 + 10 * math.cos(a)), round(54 + 4 * math.sin(a))), (round(60 + 4 * math.cos(a)), round(54 + 10 * math.sin(a))))
    disc(d, 60, 54, 2, "#e8475f")
    poly(d, "#eef0f6", 33, 58, 33, 48, 36, 43, 39, 48, 39, 58)
    poly(d, "#ffb84a", 34, 59, 38, 59, 36, 64, o=None)
    d.rectangle((35, 50, 37, 52), fill="#46a5bb")


@scene("02855")  # 칼 세이건의 말: 창백한 푸른 점과 전파 망원경
def _(d):
    sky(d, "night", 88)
    stars(d, 28, 34, 42, 84)
    poly(d, "#4a4a90", 56, Y0, 70, Y0, 50, 88, 40, 88, o=None)
    disc(d, 57, 56, 2, "#8fd3ea", "#ffffff")
    ground(d, 86, "#3a2a4a", INK)
    hill(d, 60, 92, 26, 8, "#54466c")
    poly(d, "#8a96b0", 27, 80, 33, 80, 38, 94, 22, 94)
    d.pieslice((14, 50, 50, 86), 60, 240, fill="#eef0f6", outline=INK)
    d.chord((14, 50, 50, 86), 55, 245, fill="#eef0f6", outline=INK)
    line(d, INK, 32, 68, 45, 58)
    disc(d, 45, 58, 2, "#e8475f", INK)
    for r in (5, 9):
        d.arc((45 - r, 58 - r, 45 + r, 58 + r), 290, 360, fill="#ffe48a")
    person(d, 60, 94, "#d95f78")


@scene("44497")  # 있어빌리티 교양수업: 나비넥타이 맨 펭귄이 진자를 소개하는 무대
def _(d):
    room(d, "#2f6b7c", "#a8694a", 88)
    for x in range(X0, X1, 6):
        line(d, "#2a6070", x, 38, x, 87)
    d.ellipse((18, 86, 70, 98), fill="#e0b878")
    rect(d, 46, 48, 74, 51, "#8a5240")
    for i, x in enumerate((52, 58, 64)):
        line(d, "#fff4dc", x, 51, x, 74)
        disc(d, x, 76, 3, "#c2cad8", INK)
    line(d, "#fff4dc", 70, 51, 74, 70)
    disc(d, 74, 71, 3, "#f6c453", INK)
    d.ellipse((18, 62, 40, 95), fill="#1b2440", outline=INK)
    d.ellipse((22, 72, 36, 94), fill="#ffffff")
    disc(d, 29, 62, 9, "#1b2440", INK)
    d.ellipse((23, 58, 35, 69), fill="#ffffff")
    for x in (26, 32):
        d.arc((x - 3, 59, x + 3, 65), 0, 360, fill=INK)
        dots(d, INK, (x, 62))
    poly(d, "#f6a43d", 27, 65, 31, 65, 29, 69)
    poly(d, "#e8475f", 23, 70, 29, 73, 35, 70, 35, 77, 29, 74, 23, 77)
    line(d, INK, 38, 76, 46, 70, w=3)
    for x in (22, 31):
        d.ellipse((x, 93, x + 6, 97), fill="#f6a43d", outline=INK)


@scene("72071")  # 가위는 왜 가위처럼 생겼을까: 가위와 도면, 톱니
def _(d):
    d.rectangle((X0, Y0, X1, Y1), fill="#e8f8f4")
    for v in range(X0 + 4, X1, 7):
        line(d, "#c4e4dc", v, Y0, v, Y1)
    for v in range(52, Y1, 7):
        line(d, "#c4e4dc", X0, v, X1, v)
    poly(d, "#c2cad8", 40, 75, 60, 53, 64, 55, 45, 78)
    poly(d, "#dfe6f5", 46, 75, 27, 53, 23, 55, 41, 78)
    for x in (32, 54):
        d.arc((x - 8, 79, x + 8, 95), 0, 360, fill=INK, width=5)
        d.arc((x - 7, 80, x + 7, 94), 0, 360, fill="#e8475f", width=3)
    line(d, INK, 42, 76, 36, 82, w=3)
    line(d, INK, 44, 76, 50, 82, w=3)
    disc(d, 43, 75, 2, "#f6c453", INK)
    line(d, "#2f8fa8", 15, 55, 15, 94)
    for y in (55, 94):
        line(d, "#2f8fa8", 13, y, 17, y)
    gear(d, 69, 88, 4, "#46a5bb")
    d.arc((63, 58, 73, 66), 180, 90, fill="#d9772a")
    dots(d, "#d9772a", (68, 67), (68, 69))


# ── 오늘 뭐 먹지 ──


@scene("01615")  # 오늘 뭐 먹지?: 뚜껑 열린 냉장고 앞에서 고민하는 고양이
def _(d):
    room(d, "#f7d0a8", "#d9774a", 88)
    for x in range(X0, X1, 10):
        line(d, "#c0623a", x, 89, x + 4, 98)
    rect(d, 34, 42, 62, 92, "#eef0f6")
    rect(d, 37, 45, 59, 89, "#c6ebf5")
    for y in (59, 73):
        line(d, "#8a96b0", 37, y, 59, y, w=2)
    disc(d, 42, 55, 3, "#e8475f", INK)
    rect(d, 48, 49, 53, 58, "#6fbf5f")
    disc(d, 56, 55, 2, "#f6c453", INK)
    d.ellipse((39, 65, 50, 72), fill="#fff4dc", outline=INK)
    rect(d, 53, 63, 57, 72, "#ffffff")
    poly(d, "#ffd35c", 40, 87, 50, 80, 52, 87)
    d.rectangle((54, 82, 57, 87), fill="#d95f78")
    poly(d, "#dfe6f5", 62, 42, 74, 47, 74, 96, 62, 92)
    line(d, INK, 71, 66, 71, 74)
    cat(d, 22, 96, "#e8973f", 1)
    bubble(d, 13, 52, 31, 68, "#ffffff", 0)
    d.arc((19, 54, 25, 60), 180, 90, fill=INK)
    dots(d, INK, (22, 61), (22, 64))


@scene("58712")  # 전쟁사에서 건진 별미들: 투구를 냄비 삼아 끓이는 스튜
def _(d):
    sky(d, "dusk", 84)
    poly(d, "#e8d8b0", 48, 84, 62, 56, 76, 84)
    poly(d, "#8a5240", 58, 84, 62, 68, 66, 84)
    flag(d, 62, 57, 12)
    ground(d, 84, "#8a7a4a", INK)
    for a, b in ((16, 26), (46, 36)):
        line(d, INK, a, 95, b, 55, w=3)
        line(d, "#a8694a", a, 95, b, 55)
    line(d, INK, 24, 56, 40, 56, w=2)
    line(d, INK, 31, 57, 31, 64)
    d.pieslice((18, 52, 44, 86), 0, 180, fill="#8a96b0", outline=INK)
    rect(d, 16, 67, 46, 70, "#c2cad8")
    d.ellipse((20, 64, 42, 70), fill="#d9774a", outline=INK)
    for x, c in ((25, "#f6c453"), (31, "#6fbf5f"), (37, "#fff4dc")):
        d.rectangle((x, 65, x + 2, 67), fill=c)
    for x in (26, 34):
        steam(d, x, 62)
    flame(d, 31, 97, 11)
    line(d, INK, 58, 96, 72, 88, w=3)
    line(d, "#dfe6f5", 58, 96, 72, 88)


@scene("04778")  # 밥상 위에 차려진 역사 한 숟갈: 숟가락 위에 선 작은 성문과 장군
def _(d):
    sky(d, "gold")
    d.rectangle((X0, 88, X1, Y1), fill="#a8694a")
    line(d, INK, X0, 88, X1, 88)
    d.ellipse((12, 76, 58, 92), fill="#dfe6f5", outline=INK)
    d.ellipse((16, 78, 54, 87), fill="#ffffff")
    poly(d, "#dfe6f5", 56, 82, 76, 88, 76, 92, 55, 87)
    d.pieslice((18, 70, 52, 94), 180, 360, fill="#ffffff", outline=INK)
    for x, y in ((24, 79), (30, 76), (38, 79), (45, 77), (34, 81)):
        dots(d, "#d9d9e8", (x, y), (x + 1, y))
    rect(d, 26, 64, 44, 73, "#c9a07a")
    d.pieslice((31, 66, 39, 80), 180, 360, fill=INK)
    poly(d, "#2f6b5c", 21, 64, 28, 57, 42, 57, 49, 64)
    line(d, "#6fbf9a", 28, 59, 42, 59)
    flag(d, 35, 57, 7)
    person(d, 62, 82, "#e8475f", "#33384f")
    line(d, INK, 67, 66, 67, 82)
    bowl(d, 68, 98, "#46a5bb", 8)


@scene("17134")  # 라멘이 과학이라면: 라멘 그릇에 꽂힌 온도계와 분자
def _(d):
    room(d, "#2b2a4c", "#8a5240", 88)
    poly(d, "#e8475f", X0, 38, X1, 38, X1, 48, X0, 48, o=None)
    for x in range(14, X1, 14):
        rect(d, x, 40, x + 9, 52, "#e8475f")
        line(d, "#fff4dc", x + 2, 45, x + 7, 45)
    d.pieslice((12, 44, 70, 98), 0, 180, fill="#e8475f", outline=INK)
    for x in range(18, 66, 8):
        line(d, "#fff4dc", x, 78, x + 4, 78, x + 4, 81)
    d.ellipse((12, 63, 70, 77), fill="#fff4dc", outline=INK)
    d.ellipse((15, 65, 67, 75), fill="#e8a45c")
    for i in range(6):
        d.arc((26 + i * 4, 66, 36 + i * 4, 74), 180, 360, fill="#ffe7a8")
    disc(d, 24, 70, 4, "#ffffff", INK)
    disc(d, 24, 70, 1, "#ffa04a")
    disc(d, 55, 70, 4, "#ffffff", "#e8475f")
    dots(d, "#e8475f", (54, 70), (55, 69), (56, 70))
    rect(d, 40, 48, 43, 70, "#ffffff")
    line(d, "#e8475f", 41, 54, 41, 69, w=2)
    for x, y, c in ((60, 56, "#46a5bb"), (66, 61, "#f6c453"), (67, 53, "#6fbf5f")):
        line(d, "#ffffff", 63, 57, x, y)
        disc(d, x, y, 2, c, INK)
    for x in (22, 30):
        steam(d, x, 61)


@scene("00975")  # 한국인은 왜 이렇게 먹을까?: 위에서 본 한상차림
def _(d):
    d.rectangle((X0, Y0, X1, Y1), fill="#e0b878")
    d.rounded_rectangle((12, 51, 75, 97), 5, fill="#8a4a32", outline=INK)
    d.rounded_rectangle((14, 53, 73, 95), 4, outline="#c0623a")
    for x, y, r, c in ((25, 84, 7, "#ffffff"), (45, 84, 7, "#e8673f"), (22, 63, 5, "#e8475f"), (36, 62, 5, "#6fbf5f"), (50, 62, 5, "#ffd35c"), (64, 64, 5, "#a8694a")):
        disc(d, x, y, r + 1, "#eef0f6", INK)
        disc(d, x, y, r - 1, c)
    for x, y in ((22, 82), (26, 85), (28, 82), (24, 87)):
        dots(d, "#d9d9e8", (x, y))
    for x, y in ((43, 82), (47, 86)):
        d.rectangle((x, y, x + 2, y + 2), fill="#fff4dc")
    d.ellipse((57, 76, 63, 84), fill="#f6c453", outline=INK)
    line(d, INK, 60, 84, 60, 94, w=3)
    line(d, "#f6c453", 60, 84, 60, 93)
    for x in (67, 70):
        line(d, "#f6c453", x, 76, x, 93)
    line(d, "#ffffff", 34, 72, 40, 72)


@scene("39354")  # 채소의 인문학: 갓 쓴 무와 배추, 당근 선비들
def _(d):
    sky(d, "mint", 86)
    cloud(d, 14, 43, 18, "#ffffff", "#b8e4d2")
    ground(d, 86, "#a8694a", INK)
    line(d, "#8a5240", X0, 92, X1, 92)
    # 무
    for dx in (-5, 0, 5):
        line(d, "#4e8a4a", 23, 66, 23 + dx, 54, w=3)
        line(d, "#6fbf5f", 23, 66, 23 + dx, 55)
    d.rounded_rectangle((15, 64, 31, 90), 6, fill="#ffffff", outline=INK)
    d.rectangle((16, 67, 30, 70), fill="#b8d88a")
    # 배추
    d.ellipse((35, 60, 53, 91), fill="#8fd07a", outline="#4e8a4a")
    d.ellipse((38, 65, 50, 91), fill="#e8f8c8", outline="#6fbf5f")
    line(d, "#ffffff", 44, 82, 44, 90, w=3)
    # 당근
    for dx in (-4, 0, 4):
        line(d, "#4e8a4a", 65, 68, 65 + dx, 57, w=2)
    poly(d, "#f08a3d", 57, 67, 73, 67, 67, 91, 63, 91)
    for x, y in ((23, 76), (44, 74), (65, 73)):
        dots(d, INK, (x - 3, y), (x + 3, y))
        d.arc((x - 2, y, x + 2, y + 4), 0, 180, fill=INK)
        dots(d, "#f0a08a", (x - 5, y + 2), (x + 5, y + 2))
    rect(d, 40, 53, 48, 60, INK)
    line(d, INK, 34, 61, 54, 61, w=2)
    book(d, 23, 96, 7)


@scene("90700")  # 과일로 읽는 세계사: 과일을 가득 싣고 항해하는 범선
def _(d):
    sky(d, "day", 82)
    cloud(d, 52, 41, 20, "#ffffff", "#c6ebf5")
    sea(d, 84)
    line(d, INK, 42, 42, 42, 80, w=2)
    d.rounded_rectangle((26, 46, 58, 62), 3, fill="#fff4dc", outline=INK)
    disc(d, 42, 54, 5, "#e8475f")
    line(d, "#4e8a4a", 42, 49, 44, 46)
    for x, y, r, c in ((27, 72, 5, "#e8475f"), (36, 72, 5, "#ffa04a"), (46, 73, 5, "#8fd07a"), (55, 72, 4, "#ffd35c"), (31, 66, 4, "#8d6cda"), (50, 67, 4, "#ffb0a0")):
        disc(d, x, y, r, c, INK)
        dots(d, "#ffffff", (x - 1, y - 2))
        line(d, "#4e8a4a", x, y - r, x + 1, y - r - 2)
    poly(d, "#ffd35c", 58, 64, 61, 63, 65, 70, 63, 75, 60, 73, 61, 69)
    poly(d, "#a8694a", 12, 74, 70, 74, 74, 70, 68, 90, 22, 90)
    line(d, "#d9986a", 16, 78, 69, 78)
    for x in (28, 40, 52):
        disc(d, x, 83, 2, "#33255f", INK)
    line(d, "#d8f6fa", 14, 91, 74, 91)
    flag(d, 42, 43, 6)


@scene("09294")  # 호모 코쿠엔스의 음식 이야기: 동굴 벽화 앞에서 고기 굽는 원시인
def _(d):
    bands(d, 16, Y1, ("#c98a5a", "#b9794f", "#a8694a"))
    for x, y in ((14, 62), (26, 55), (62, 57)):
        line(d, "#7a3a2a", x, y, x + 8, y, w=3)
        line(d, "#7a3a2a", x, y, x - 1, y + 5)
        line(d, "#7a3a2a", x + 8, y, x + 8, y + 5)
        line(d, "#7a3a2a", x + 8, y - 1, x + 11, y - 4)
    ground(d, 90, "#6b4338", INK)
    disc(d, 54, 84, 14, "#d9986a")
    for x in (43, 66):
        line(d, INK, x, 94, x, 74, w=2)
    line(d, INK, 41, 74, 68, 74)
    d.ellipse((47, 69, 61, 79), fill="#a8523a", outline=INK)
    for x in (45, 63):
        disc(d, x, 74, 1, "#ffffff", INK)
    flame(d, 54, 94, 13)
    d.rounded_rectangle((20, 79, 33, 93), 4, fill="#e8973f", outline=INK)
    for x, y in ((23, 84), (28, 87), (30, 82)):
        dots(d, "#6b4338", (x, y), (x + 1, y))
    d.rounded_rectangle((17, 63, 35, 82), 5, fill="#5c3431", outline=INK)
    d.rectangle((22, 67, 31, 74), fill="#ffd9b0")
    for x in (24, 29):
        d.rectangle((x, 70, x, 71), fill=INK)
    line(d, INK, 25, 77, 28, 77)
    line(d, "#ffd9b0", 33, 84, 41, 78, w=2)


# ── 첫 문장 ──


@scene("56144")  # 나를 위로하는 글쓰기: 종이에서 뻗은 손이 어깨를 토닥이는 책상
def _(d):
    room(d, "#7d4f16", "#4d2c0b", 88)
    disc(d, 34, 76, 22, "#a8702a")
    table(d, 88)
    lamp(d, 20, 88, "#f6c453", "#ffe0a0")
    bust(d, 58, 94, "#46a5bb", "#5c3431", "shut", "smile", True)
    d.rectangle((X0, 92, X1, Y1), fill="#a8694a")
    line(d, INK, X0, 91, X1, 91)
    rect(d, 32, 93, 54, 98, "#fffaf0")
    line(d, "#fffaf0", 40, 92, 39, 82, 46, 78, w=5)
    d.ellipse((43, 74, 51, 81), fill="#fffaf0", outline=INK)
    for x in (46, 48):
        line(d, "#b9a58a", x, 76, x, 79)
    heart(d, 41, 65, 1)


@scene("10744")  # 글쓰는 삶을 위한 일 년: 사계절이 담긴 네 칸과 펜
def _(d):
    for i, c in enumerate(("#ffd4dc", "#a9def0", "#ffc88a", "#c8d4f0")):
        x, y = X0 + i % 2 * 35, 38 + i // 2 * 30
        d.rectangle((x, y, x + 35, y + 30), fill=c)
    tree(d, 26, 66, 9, "#f7a8bc", "#d98a9c")
    tree(d, 62, 66, 9)
    tree(d, 26, 96, 9, "#e8773f", "#c0522a")
    line(d, "#8a5240", 62, 96, 62, 78, w=2)
    for x, y in ((55, 77), (69, 77), (57, 72), (67, 72)):
        line(d, "#8a5240", 62, 84, x, y)
        disc(d, x, y, 2, "#ffffff")
    for x, y in ((50, 74), (72, 84), (53, 88), (70, 92)):
        dots(d, "#ffffff", (x, y), (x + 1, y))
    line(d, INK, 44, 38, 44, 98)
    line(d, INK, X0, 68, X1, 68)
    pencil(d, 34, 80, 18)


@scene("73173")  # 글 쓰는 것이 아니다, 짓는 것이다: 연필과 책으로 짓는 집
def _(d):
    sky(d, "day", 88)
    ground(d, 90, "#e0b878", INK)
    stack(d, 38, 89, 5, 15)
    poly(d, "#fff4dc", 20, 68, 38, 57, 56, 68)
    line(d, "#b9a58a", 29, 66, 46, 66)
    line(d, "#b9a58a", 33, 63, 43, 63)
    rect(d, 34, 78, 41, 89, "#6b4338")
    for y in range(56, 90, 5):
        line(d, "#f6c453", 62, y, 70, y + 5)
        line(d, "#f6c453", 70, y, 62, y + 5)
    line(d, INK, 61, 54, 61, 90)
    line(d, INK, 71, 54, 71, 90)
    line(d, INK, 44, 55, 76, 55, w=3)
    line(d, "#f6c453", 45, 55, 75, 55)
    line(d, INK, 48, 56, 48, 60)
    person(d, 16, 95, "#e8475f", "#f6c453")
    rect(d, 21, 92, 28, 95, "#46a5bb")


@scene("15475")  # 나는 왜 똑같은 생각만 할까: 미로 위로 사다리를 놓은 사람
def _(d):
    sky(d, "gold", 70)
    d.rectangle((X0, 70, X1, Y1), fill="#c98a3d")
    line(d, INK, X0, 70, X1, 70)
    w = "#6b4312"
    for p in ((14, 75, 74, 75), (14, 75, 14, 95), (74, 75, 74, 95), (14, 95, 40, 95), (48, 95, 74, 95), (20, 80, 40, 80), (20, 80, 20, 90), (26, 85, 48, 85), (48, 80, 48, 90), (54, 80, 68, 80), (68, 80, 68, 90), (54, 85, 54, 95), (60, 85, 60, 90), (26, 90, 40, 90)):
        line(d, w, *p, w=2)
    for x in (30, 36):
        line(d, INK, x, 58, x, 84)
    for y in range(60, 84, 4):
        line(d, "#fff4dc", 31, y, 35, y)
    person(d, 33, 66, "#e8475f")
    bulb(d, 56, 60, 6)


# ── 말실수 ──


@scene("28694")  # 예민한 사람을 위한 좋은 심리 습관: 커다란 귀의 토끼가 귀마개 하고 차 마시기
def _(d):
    room(d, "#ffd9a0", "#a8694a", 90)
    disc(d, 43, 78, 24, "#ffecc4")
    for x in (37, 49):
        d.ellipse((x - 4, 51, x + 4, 73), fill="#ffffff", outline=INK)
        d.ellipse((x - 2, 55, x + 2, 71), fill="#ffc4d0")
    d.rounded_rectangle((30, 82, 56, 98), 6, fill="#46a5bb", outline=INK)
    d.ellipse((31, 65, 55, 85), fill="#ffffff", outline=INK)
    for x in (31, 55):
        disc(d, x, 75, 4, "#e8475f", INK)
    for x in (38, 48):
        line(d, INK, x - 2, 74, x, 75, x + 2, 74)
    dots(d, "#d95f78", (43, 77), (42, 77), (44, 77))
    d.arc((40, 76, 46, 81), 20, 160, fill=INK)
    mug(d, 43, 95, "#f6c453")
    for x, y in ((14, 60), (66, 58), (70, 78), (14, 82)):
        line(d, "#d9772a", x, y, x + 3, y - 3, x + 5, y + 1, x + 8, y - 2)


@scene("57468")  # 삶의 무기가 되는 심리학: 하트가 그려진 방패와 책을 든 기사
def _(d):
    sky(d, "dusk", 88)
    ground(d, 88, "#5c3a2a", INK)
    rect(d, 12, 58, 24, 88, "#8a7f9c")
    for x in (12, 17, 22):
        rect(d, x - 1, 54, x + 2, 59, "#8a7f9c")
    d.rounded_rectangle((36, 68, 56, 90), 4, fill="#c2cad8", outline=INK)
    d.rounded_rectangle((36, 49, 56, 69), 6, fill="#dfe6f5", outline=INK)
    rect(d, 39, 57, 53, 61, INK)
    for x in (43, 49):
        dots(d, "#ffe48a", (x, 59))
    line(d, INK, 46, 62, 46, 67)
    poly(d, "#e8475f", 44, 49, 46, 41, 53, 43, 49, 49)
    for x in (39, 49):
        rect(d, x, 89, x + 5, 96, "#8a96b0")
    poly(d, "#8d6cda", 22, 68, 42, 68, 42, 82, 32, 92, 22, 82)
    heart(d, 32, 77, 2, "#ffb0c0")
    rect(d, 58, 72, 70, 86, "#f6c453")
    line(d, "#fff4dc", 60, 85, 69, 85)
    line(d, "#8a4d12", 61, 77, 67, 77)


@scene("11715")  # 우아한 관찰주의자: 오페라글라스로 그림 속을 보는 숙녀
def _(d):
    room(d, "#e8c078", "#8a5240", 90)
    rect(d, 48, 42, 75, 72, "#c9722a")
    rect(d, 51, 45, 72, 69, "#c6ebf5")
    d.rectangle((52, 60, 71, 68), fill="#6fbf5f")
    tree(d, 62, 68, 6)
    cat(d, 58, 88, "#1b2440", 1)
    d.rounded_rectangle((14, 78, 42, 100), 7, fill="#d95f78", outline=INK)
    d.ellipse((19, 57, 37, 78), fill="#ffd9b0", outline=INK)
    d.pieslice((16, 54, 38, 76), 100, 330, fill="#5c3431", outline=INK)
    d.ellipse((15, 50, 26, 60), fill="#5c3431", outline=INK)
    d.rectangle((27, 63, 36, 73), fill="#ffd9b0")
    rect(d, 33, 63, 43, 69, "#f6c453")
    disc(d, 43, 66, 3, "#d8f6fa", INK)
    line(d, INK, 36, 69, 36, 80)
    line(d, INK, 31, 74, 34, 74)
    for i in range(5):
        dots(d, "#fff4dc", (46 + i * 2, 65 - i // 2))


@scene("05444")  # 일언력: 긴 두루마리에서 잘라 낸 빛나는 한 줄
def _(d):
    bands(d, 16, Y1, ("#7d4f16", "#a8702a", "#c98a3d", "#e0a84a"))
    rect(d, 16, 32, 46, 84, "#fffaf0")
    for i in range(10):
        line(d, "#c9b490", 20, 38 + i * 4, 42 - (i * 7) % 9, 38 + i * 4)
    for y in (30, 82):
        d.rounded_rectangle((12, y, 50, y + 5), 2, fill="#8a5240", outline=INK)
    disc(d, 58, 60, 17, "#ffd97c")
    disc(d, 58, 60, 12, "#ffecb4")
    d.rounded_rectangle((40, 53, 76, 66), 2, fill="#ffffff", outline=INK)
    line(d, "#e8475f", 45, 59, 71, 59, w=3)
    for a in range(10):
        u, v = math.cos(a * math.pi / 5), math.sin(a * math.pi / 5)
        if u > -0.3:
            line(d, "#fff8d8", 58 + 14 * u, 60 + 14 * v, 58 + 18 * u, 60 + 18 * v)
    ground(d, 90, "#4d2c0b", INK)
    for x in (56, 66):
        d.arc((x - 4, 88, x + 4, 96), 0, 360, fill="#e8475f", width=2)
    poly(d, "#dfe6f5", 58, 89, 68, 73, 70, 75, 62, 89)
    poly(d, "#c2cad8", 64, 89, 54, 73, 52, 75, 60, 89)


@scene("44550")  # 생각의 기술: 뒤엉킨 실타래가 머리에서 나와 가지런해진다
def _(d):
    bands(d, 16, Y1, ("#ffe59a", "#ffd97c", "#ffcb60"))
    d.ellipse((12, 36, 48, 74), fill="#ffd9b0", outline=INK)
    poly(d, "#ffd9b0", 46, 54, 52, 61, 46, 63, o=None)
    line(d, INK, 47, 54, 52, 61, 46, 63)
    d.rectangle((20, 68, 38, 90), fill="#ffd9b0")
    line(d, INK, 20, 68, 20, 90)
    line(d, INK, 38, 72, 38, 90)
    d.rounded_rectangle((11, 86, 48, 104), 6, fill="#8d6cda", outline=INK)
    line(d, INK, 41, 58, 44, 58)
    line(d, INK, 42, 67, 45, 67)
    for i in range(7):
        a = i * 1.1
        d.arc((17 + 3 * math.cos(a), 40 + 3 * math.sin(a), 36 + 3 * math.cos(a), 58 + 3 * math.sin(a)), i * 50, i * 50 + 250, fill=("#e8475f", "#46a5bb", "#4e8a4a")[i % 3])
    for i, c in enumerate(("#e8475f", "#46a5bb", "#4e8a4a")):
        y = 40 + i * 12
        line(d, c, 34, 48 + i, 50, y, 58, y)
        rect(d, 58, y - 4, 74, y + 4, c)
        line(d, "#ffffff", 61, y, 71 - i * 2, y)


# ── 랜선 집사 만성 그리움 ──


def dog(d, x, y, c="#e0b070", ear="#a8694a", side=1, gray=False):
    """앉은 개. (x, y)는 앞발 아래."""
    line(d, INK, x - side * 8, y - 3, x - side * 13, y - 9, w=3)
    line(d, c, x - side * 8, y - 3, x - side * 13, y - 9)
    oval(d, x - side * 3, y - 7, 8, 8, c)
    rect(d, x + side * 2 - 2, y - 9, x + side * 2 + 2, y, c)
    oval(d, x + side * 3, y - 19, 8, 7, c)
    oval(d, x + side * 9, y - 17, 4, 3, "#fff4dc" if gray else c)
    oval(d, x - side * 4, y - 18, 3, 6, ear)
    dots(d, INK, (x + side * 4, y - 21), (x + side * 4, y - 20), (x + side * 12, y - 18), (x + side * 12, y - 19))


@scene("66070")  # 노견만세: 노을 언덕에 나란히 앉은 늙은 개와 사람의 뒷모습
def _(d):
    bands(d, 16, 80, ("#f7b0a0", "#f9c79a", "#ffe0a0"))
    sun(d, 58, 62, 9, rays=False)
    hill(d, 40, 104, 60, 28, "#6f9f55")
    dog(d, 54, 88, "#d9c3a0", "#a88f70", gray=True)
    d.rounded_rectangle((18, 66, 36, 89), 5, fill="#5d7fb0", outline=INK)
    oval(d, 27, 58, 7, 8, "#5c3431")
    line(d, INK, 36, 76, 45, 80)
    for x in (14, 68, 75):
        flower(d, x, 95, "#ffffff", 5)


@scene("90005")  # 그 산 그 사람 그 개: 산길을 오르는 우체부와 앞서 가는 개
def _(d):
    sky(d, "day", 90)
    mountain(d, 60, 78, 30, 36, "#6f9fa8", None, "#56828f")
    mountain(d, 24, 80, 28, 28, "#7fb58f", None, "#619a75")
    ground(d, 78, "#8fc46a", "#5f9a52")
    poly(d, "#f3dfb4", 14, 98, 34, 98, 52, 84, 44, 80, 40, 80, 44, 85, o=None)
    person(d, 34, 90, "#4e7a4a")
    rect(d, 28, 81, 32, 87, "#a8694a")
    oval(d, 51, 84, 5, 2, "#8a5240")
    oval(d, 57, 81, 3, 2, "#8a5240")
    for x in (48, 54):
        line(d, INK, x, 86, x, 88)
    pine(d, 70, 92, 20)


@scene("94086")  # 코타로와 나: 이불 위에서 함께 낮잠 자는 사람과 강아지
def _(d):
    room(d, "#cfe6e8", "#d9a878", 70, "#c0dade")
    window(d, 48, 42, 22, 18, "#ffe59a", "#ffffff")
    rect(d, 12, 68, 76, 92, "#fff4dc")
    d.rounded_rectangle((14, 58, 32, 72), 4, fill="#ffffff", outline=INK)
    oval(d, 24, 65, 7, 6, "#ffd9b0")
    d.pieslice((16, 57, 32, 71), 170, 350, fill="#5c3431", outline=INK)
    line(d, INK, 20, 67, 22, 67)
    line(d, INK, 26, 67, 28, 67)
    oval(d, 46, 67, 10, 6, "#f3c98a")
    oval(d, 38, 64, 6, 5, "#f3c98a")
    oval(d, 34, 66, 3, 2, "#fff4dc")
    line(d, INK, 37, 63, 39, 63)
    rect(d, 12, 74, 76, 95, "#e0707f")
    for x in range(18, 76, 9):
        heart(d, x, 84 + x % 2 * 4, 1, "#ffd6dc", None)


@scene("76627")  # 모든 개는 다르다: 저마다 다르게 생긴 개 네 마리
def _(d):
    bands(d, 16, Y1, ("#ffe59a", "#ffdf8a"))
    ground(d, 90, "#8fc46a", "#5f9a52")
    dog(d, 22, 91, "#ffffff", "#33384f")
    dog(d, 66, 91, "#8a5240", "#5c3431", -1)
    oval(d, 44, 86, 11, 4, "#d9774a")
    oval(d, 55, 81, 4, 4, "#d9774a")
    for x in (36, 40, 48, 52):
        rect(d, x, 88, x + 1, 92, "#d9774a")
    dots(d, INK, (57, 80), (59, 82))
    for x, y in ((24, 50), (44, 56), (64, 50)):
        oval(d, x, y + 2, 4, 3, "#c49a4a", None)
        for dx, dy in ((-4, -2), (-1, -4), (2, -4), (5, -2)):
            disc(d, x + dx, y + dy, 1, "#c49a4a")


@scene("14039")  # 동물원에서 프렌치 키스하기: 기린이 목을 숙여 사육사와 인사한다
def _(d):
    sky(d, "day", 86)
    cloud(d, 12, 44, 20, "#ffffff", "#c6ebf5")
    ground(d, 86, "#8fc46a", "#5f9a52")
    line(d, INK, 68, 98, 64, 66, w=9)
    line(d, "#f6c453", 68, 98, 64, 66, w=7)
    oval(d, 55, 65, 10, 6, "#f6c453")
    oval(d, 47, 67, 4, 4, "#ffe7a8")
    for x, y in ((65, 72), (68, 79), (65, 86), (60, 63)):
        d.rectangle((x - 1, y - 1, x + 1, y + 2), fill="#a8694a")
    for x in (59, 63):
        line(d, INK, x, 59, x, 56)
        dots(d, "#a8694a", (x, 55))
    dots(d, INK, (54, 63), (54, 64))
    bust(d, 24, 93, "#6f9f55", "#33384f", "shut", "smile")
    heart(d, 41, 58, 1)


@scene("10536")  # 솔로몬의 반지: 반지를 가운데 두고 말을 거는 거위와 물고기
def _(d):
    bands(d, 16, Y1, ("#4a3a78", "#5d4a90", "#7060a5"))
    stars(d, 536, 14, 42, 60)
    d.ellipse((30, 54, 58, 82), outline=INK, width=6)
    d.ellipse((31, 55, 57, 81), outline="#f6c453", width=4)
    poly(d, "#96e4ee", 38, 52, 44, 44, 50, 52, 44, 58)
    line(d, INK, 20, 86, 18, 66, w=6)
    line(d, "#ffffff", 20, 86, 18, 66, w=4)
    oval(d, 18, 64, 5, 4, "#ffffff")
    poly(d, "#ff9f4a", 22, 63, 28, 65, 22, 67)
    oval(d, 20, 91, 9, 6, "#ffffff")
    dots(d, INK, (19, 63))
    oval(d, 68, 74, 7, 4, "#ff8a5c")
    poly(d, "#ff8a5c", 74, 74, 79, 69, 79, 79)
    dots(d, INK, (64, 73))
    for x, y in ((60, 66), (62, 61)):
        disc(d, x, y, 1, "#c6ebf5")
    ground(d, 94, "#33285a")


# ── 드라마 완결 뒤 공허 ──


@scene("60340")  # 백년의 고독: 노란 나비가 날아오르는 외딴 마을의 큰 나무
def _(d):
    bands(d, 16, 84, ("#4f8f8a", "#7ab59a", "#c6d99a"))
    ground(d, 84, "#a8794a", "#7a5232")
    tree(d, 30, 88, 15, "#3f8a5c", "#2a6343", 22)
    house(d, 62, 88, 20, 13, "#fff4dc", "#c4684a")
    for x, y in ((48, 48), (58, 54), (52, 62), (68, 46), (70, 60), (44, 56), (62, 66)):
        poly(d, "#ffd35c", x, y, x - 3, y - 3, x - 3, y + 2, o=None)
        poly(d, "#ffe59a", x, y, x + 3, y - 3, x + 3, y + 2, o=None)
        dots(d, INK, (x, y))


@scene("76002")  # 어얼구나강의 오른쪽: 자작나무 숲 강가의 순록과 천막
def _(d):
    bands(d, 16, 70, ("#aebfdc", "#d3dcec"))
    for x in (13, 21, 66, 74):
        rect(d, x, 40, x + 3, 80, "#fffaf0")
        for y in (46, 55, 66, 73):
            line(d, INK, x + 1, y, x + 2, y)
    ground(d, 70, "#eef3fa", "#c6d4e8")
    poly(d, "#4f8fc0", 9, 98, 79, 98, 79, 86, 50, 84, 30, 90, 9, 88, o=None)
    poly(d, "#c49a6a", 28, 80, 40, 52, 52, 80)
    poly(d, "#5c3431", 37, 80, 40, 66, 43, 80, o=None)
    for s in (-1, 1):
        line(d, INK, 40, 54, 40 + s * 4, 47)
    steam(d, 40, 45)
    oval(d, 60, 72, 6, 4, "#8a6a52")
    oval(d, 55, 66, 3, 3, "#8a6a52")
    for x in (56, 63):
        line(d, INK, x, 75, x, 81)
    line(d, INK, 55, 63, 52, 57)
    line(d, INK, 56, 63, 58, 56)
    line(d, INK, 53, 59, 50, 58)


@scene("71286")  # 내일: 시간이 어긋난 두 창 사이를 오가는 노트북 편지
def _(d):
    rect(d, X0, Y0, 44, Y1, "#26305a", None)
    rect(d, 45, Y0, X1, Y1, "#f3b98a", None)
    clock(d, 26, 52, 9, (0, -5), (4, 2))
    clock(d, 62, 52, 9, (-4, 2), (0, -6))
    for x, c in ((26, "#46a5bb"), (62, "#d95f78")):
        rect(d, x - 11, 72, x + 11, 86, "#33384f")
        rect(d, x - 9, 74, x + 9, 84, c)
        poly(d, "#c2cad8", x - 13, 91, x + 13, 91, x + 11, 87, x - 11, 87)
    rect(d, 38, 60, 50, 68, "#fffaf0")
    line(d, INK, 38, 60, 44, 65, 50, 60)
    line(d, INK, 44, Y0, 44, 58)
    line(d, INK, 44, 70, 44, Y1)


# ── 옛날 생각 과다 분비 ──


@scene("61523")  # 어릴 적 그 책: 다락방 상자에서 꺼낸 동화책과 곰 인형
def _(d):
    poly(d, "#a8794a", X0, 40, 44, 16, X1, 40, X1, 84, X0, 84, o=None)
    for y in range(44, 84, 8):
        line(d, "#8a5f3a", X0, y, X1, y)
    disc(d, 58, 52, 8, "#ffe59a", INK)
    line(d, INK, 50, 52, 66, 52)
    line(d, INK, 58, 44, 58, 60)
    ground(d, 82, "#7a5232", INK)
    rect(d, 13, 72, 40, 92, "#c49a6a")
    poly(d, "#d9b98a", 13, 72, 7, 65, 18, 65, 22, 72)
    for x, c, h in ((18, "#d95f78", 9), (24, "#46a5bb", 12), (30, "#f6c453", 8)):
        rect(d, x, 72 - h, x + 5, 72, c)
    oval(d, 60, 86, 8, 7, "#b9794f")
    oval(d, 60, 75, 7, 6, "#b9794f")
    for s in (-5, 5):
        disc(d, 60 + s, 69, 2, "#b9794f", INK)
    oval(d, 60, 77, 3, 2, "#f3dfb4")
    dots(d, INK, (57, 74), (63, 74), (60, 76))


@scene("18086")  # 윤미네집: 벽에 걸린 가족 사진들과 필름 카메라
def _(d):
    room(d, "#e6dccb", "#a8694a", 82, "#dacdb8")
    for x, y, n in ((14, 42, 1), (36, 42, 3), (60, 42, 2)):
        rect(d, x, y, x + 17, y + 19, "#ffffff")
        rect(d, x + 2, y + 2, x + 15, y + 14, "#8a8f9c")
        for i in range(n):
            cx = x + 9 + (i - (n - 1) / 2) * 5
            disc(d, cx, y + 7, 2, "#f3f3f3")
            d.rectangle((cx - 2, y + 10, cx + 2, y + 14), fill="#33384f")
    table(d, 82)
    rect(d, 28, 72, 58, 88, "#33384f")
    rect(d, 28, 72, 58, 76, "#c2cad8")
    rect(d, 36, 68, 46, 72, "#c2cad8")
    disc(d, 43, 81, 6, "#5d6a88", INK)
    disc(d, 43, 81, 3, "#96e4ee")
    dots(d, "#ffffff", (41, 79))


@scene("59059")  # 청춘을 달리다: 카세트테이프에서 풀려나온 길을 달리는 사람
def _(d):
    bands(d, 16, Y1, ("#f79a7a", "#f9b98a", "#ffd9a0"))
    rect(d, 14, 44, 56, 70, "#33384f")
    rect(d, 18, 48, 52, 60, "#fff4dc")
    line(d, "#d95f78", 20, 51, 50, 51)
    for x in (27, 43):
        disc(d, x, 57, 4, "#ffffff", INK)
        dots(d, INK, (x, 57))
    poly(d, "#5d6a88", 24, 70, 28, 64, 42, 64, 46, 70)
    line(d, "#7a4a3c", 50, 68, 66, 72, 72, 82, 60, 90, 30, 92, 9, 96, w=4)
    person(d, 40, 91, "#46a5bb")
    for x, y in ((66, 48), (72, 58)):
        line(d, INK, x, y, x, y - 7, x + 4, y - 6)
        disc(d, x - 1, y, 2, INK)


# ── 눈물 버튼 고장 ──


@scene("00316")  # 가족, 당신이 고맙습니다: 둥근 밥상에 모인 식구들
def _(d):
    room(d, "#f9d9b0", "#c49a6a", 78, "#f3cda0")
    lamp(d, 44, 46)
    for x, c, h in ((18, "#8d6cda", "#33384f"), (70, "#4e8a4a", "#8a8f9c")):
        d.rounded_rectangle((x - 8, 68, x + 8, 86), 4, fill=c, outline=INK)
        oval(d, x, 62, 6, 6, "#ffd9b0")
        d.pieslice((x - 7, 54, x + 7, 67), 180, 360, fill=h, outline=INK)
    oval(d, 44, 86, 26, 8, "#a8694a")
    oval(d, 44, 84, 26, 8, "#d9986a")
    for x, y in ((32, 82), (56, 82), (44, 87)):
        disc(d, x, y, 4, "#ffffff", INK)
        oval(d, x, y - 1, 2, 1, "#ffe59a", None)
    steam(d, 44, 76)


@scene("60835")  # 천국에서 온 편지: 구름 위에서 편지를 물고 내려오는 흰 새
def _(d):
    bands(d, 16, Y1, ("#7ab8e0", "#a5d3ee", "#d6ecf7", "#fff0d0"))
    for x, y, w in ((10, 42, 26), (52, 46, 26), (28, 84, 34), (8, 90, 28), (56, 88, 24)):
        cloud(d, x, y, w, "#ffffff", "#c6dcee")
    fly(d, 40, 62, 9)
    rect(d, 48, 66, 62, 76, "#fffaf0")
    line(d, INK, 48, 66, 55, 72, 62, 66)
    heart(d, 55, 72, 1, o=None)
    line(d, INK, 42, 63, 48, 67)


@scene("59718")  # 천만명의 눈물: 눈물방울 속에 비친 작은 마을
def _(d):
    bands(d, 16, Y1, ("#5d6f9e", "#7488b5", "#8fa3cc"))
    poly(d, "#b9e6f5", 44, 38, 60, 68, 28, 68)
    oval(d, 44, 74, 18, 17, "#b9e6f5")
    d.polygon([(44, 42), (59, 70), (29, 70)], fill="#b9e6f5")
    d.pieslice((28, 59, 60, 90), 0, 180, fill="#8fc46a")
    house(d, 38, 79, 12, 8, roof="#d95f78")
    house(d, 51, 81, 11, 7, roof="#46a5bb")
    line(d, "#ffffff", 33, 66, 32, 72)
    for x, y in ((14, 50), (72, 46), (16, 82), (74, 78)):
        poly(d, "#b9e6f5", x, y - 6, x + 3, y, x - 3, y, o=None)
        disc(d, x, y + 1, 3, "#b9e6f5")


@scene("19806")  # 맛있는 위로: 불 켜진 심야 식당 카운터의 따끈한 스튜
def _(d):
    room(d, "#3a2a4a", "#a8694a", 80, "#453458")
    rect(d, 9, 40, 79, 46, "#d95f78")
    for x in range(9, 79, 10):
        d.pieslice((x, 41, x + 10, 51), 0, 180, fill="#ffffff" if x // 10 % 2 else "#d95f78", outline=INK)
    lamp(d, 24, 60)
    lamp(d, 64, 60)
    table(d, 82)
    y = bowl(d, 44, 95, "#46a5bb", 15)
    oval(d, 44, y, 15, 3, "#d9772a")
    for x, c in ((38, "#8fc46a"), (45, "#fff4dc"), (51, "#e8475f")):
        disc(d, x, y, 1, c)
    steam(d, 44, y - 6)


# ── 비 오는 날 감성 범람 ──


def rain(d, seed, n=26, y0=40, y1=92, c="#a9c4e8"):
    for i in range(n):
        x, y = X0 + 2 + (i * 31 + seed) % 66, y0 + (i * 17 + seed) % (y1 - y0)
        line(d, c, x, y, x - 1, y + 4)


@scene("89920")  # 빗방울이 후두둑: 빨간 우산을 쓰고 물웅덩이를 건너는 사람
def _(d):
    bands(d, 16, Y1, ("#8296b8", "#9fb0cc", "#b9c6dc"))
    rain(d, 3, 34)
    ground(d, 88, "#6f7fa0", "#56659a")
    oval(d, 60, 93, 14, 3, "#a9c4e8", "#8296b8")
    line(d, INK, 40, 62, 40, 82)
    d.pieslice((20, 46, 60, 82), 180, 360, fill="#e8475f", outline=INK)
    for x in (30, 40, 50):
        line(d, "#a3343f", 40, 47, x, 64)
    person(d, 38, 91, "#f6c453")
    for x, y in ((52, 90), (68, 89)):
        dots(d, "#ffffff", (x, y), (x + 2, y - 1), (x - 2, y - 1))


@scene("03010")  # 한 사람의 노래가 온 거리에 노래를: 창문마다 노래가 번지는 골목
def _(d):
    bands(d, 16, Y1, ("#2f3a6b", "#46508a"))
    block(d, 9, 90, 18, 40, "#5d4a78", seed=2)
    block(d, 62, 90, 17, 46, "#4a5a88", seed=3)
    ground(d, 88, "#33384f", INK)
    person(d, 44, 92, "#d95f78")
    for i, (x, y) in enumerate(((36, 72), (52, 66), (34, 56), (56, 52), (44, 46), (44, 60))):
        c = ("#ffe59a", "#f49aa8", "#96e4ee")[i % 3]
        line(d, c, x, y, x, y - 7, x + 4, y - 6)
        disc(d, x - 1, y, 2, c)


@scene("36818")  # 축복: 비 갠 창가에 놓인 꽃과 무지개
def _(d):
    bands(d, 16, Y1, ("#a5d3ee", "#c6e4f3", "#e4f3f7"))
    for i, c in enumerate(("#e8475f", "#ff9f4a", "#ffd35c", "#6fbf5f", "#46a5bb", "#8d6cda")):
        d.arc((12 + i * 2, 46 + i * 2, 76 - i * 2, 110 - i * 2), 180, 360, fill=c, width=2)
    ground(d, 84, "#fff4dc", INK)
    rect(d, 38, 74, 50, 92, "#c6ebf5")
    for x, y, c in ((36, 72, "#d95f78"), (44, 66, "#ffffff"), (52, 71, "#f6c453"), (40, 64, "#c0a8f8")):
        line(d, "#4e8a4a", 44, 78, x, y)
        disc(d, x, y, 4, c, INK)
        dots(d, "#8a5240", (x, y))
    for x, y in ((16, 60), (70, 56), (22, 78)):
        disc(d, x, y, 1, "#ffffff")


# ── 월급 통장 순간 이동 ──


def coin(d, x, y, r=5):
    disc(d, x, y, r, "#f6c453", INK)
    d.ellipse((x - r + 2, y - r + 2, x + r - 2, y + r - 2), outline="#c98a1f")


@scene("11463")  # 만화로 보는 경제학: 만화 칸 사이를 굴러가는 동전
def _(d):
    rect(d, X0, Y0, X1, Y1, "#ffffff", None)
    for x0, y0, x1, y1, c in ((11, 40, 42, 66, "#96e4ee"), (45, 40, 77, 66, "#ffe59a"), (11, 69, 77, 96, "#f9c0c8")):
        rect(d, x0, y0, x1, y1, c)
    coin(d, 26, 54, 7)
    house(d, 61, 64, 16, 10)
    line(d, INK, 14, 90, 28, 82, 40, 88, 54, 76, 72, 74, w=2)
    poly(d, INK, 68, 71, 76, 73, 70, 79)
    bubble(d, 14, 72, 30, 79)
    coin(d, 40, 82, 4)


@scene("79415")  # 도시락 경제학: 밥과 동전과 그래프가 담긴 도시락
def _(d):
    rect(d, X0, Y0, X1, Y1, "#8fc46a", None)
    for x in range(9, 79, 10):
        rect(d, x, Y0, x + 4, Y1, "#a5d380", None)
    d.rounded_rectangle((14, 48, 74, 92), 5, fill="#d95f78", outline=INK)
    rect(d, 18, 52, 44, 88, "#ffffff")
    disc(d, 31, 70, 4, "#e8475f", INK)
    rect(d, 47, 52, 70, 68, "#ffe59a")
    for x, y in ((53, 60), (60, 58), (65, 63)):
        coin(d, x, y, 3)
    rect(d, 47, 71, 70, 88, "#c6ebf5")
    for i, h in enumerate((5, 9, 7, 13)):
        d.rectangle((50 + i * 5, 87 - h, 52 + i * 5, 86), fill="#46a5bb")


@scene("05328")  # 경제공부를 해야겠다면: 구명 튜브를 탄 돼지 저금통
def _(d):
    sky(d, "day", 74)
    sea(d, 74)
    sun(d, 68, 48, 6)
    oval(d, 40, 72, 17, 12, "#f49aa8")
    oval(d, 54, 70, 5, 4, "#f7b9c4")
    dots(d, INK, (53, 70), (56, 70), (48, 65), (48, 66))
    poly(d, "#f49aa8", 42, 62, 46, 55, 50, 63)
    rect(d, 35, 60, 43, 61, INK)
    coin(d, 39, 52, 5)
    d.arc((17, 72, 65, 92), 0, 180, fill=INK, width=9)
    d.arc((18, 73, 64, 91), 0, 180, fill="#ffffff", width=7)
    for a in (20, 80, 140):
        d.arc((18, 73, 64, 91), a, a + 24, fill="#e8475f", width=7)


# ── 뉴스 시청 후 답답함 ──


@scene("25241")  # 뉴스의 시대: 쏟아지는 신문 파도 앞에서 차를 마시는 사람
def _(d):
    bands(d, 16, Y1, ("#8d9cc0", "#a9b5d3"))
    for x, y, w in ((10, 44, 24), (34, 40, 24), (56, 46, 22), (50, 60, 26), (62, 74, 17)):
        rect(d, x, y, x + w, y + 16, "#fffaf0")
        d.rectangle((x + 2, y + 2, x + w - 3, y + 4), fill="#33384f")
        d.rectangle((x + 2, y + 7, x + w // 2 - 1, y + 13), fill="#c2cad8")
        for k in (7, 10, 13):
            line(d, "#8a8f9c", x + w // 2 + 2, y + k, x + w - 3, y + k)
    ground(d, 90, "#5d6a88", INK)
    bust(d, 26, 94, "#8d6cda", "#33384f", "shut", "flat")
    mug(d, 46, 96, "#f6c453")


@scene("41347")  # 정의란 무엇인가: 선로 갈림길 위에 놓인 저울
def _(d):
    sky(d, "dusk", 84)
    ground(d, 82, "#8a7a6a", INK)
    for x0, x1 in ((40, 12), (48, 76)):
        line(d, "#33384f", 44, 98, x0, 90, x1, 82, w=2)
    line(d, INK, 44, 46, 44, 84, w=3)
    rect(d, 34, 84, 54, 88, "#f6c453")
    line(d, "#f6c453", 20, 54, 68, 48, w=2)
    disc(d, 44, 47, 3, "#f6c453", INK)
    for x, y in ((20, 54), (68, 48)):
        line(d, INK, x, y, x - 7, y + 16)
        line(d, INK, x, y, x + 7, y + 16)
        d.pieslice((x - 9, y + 10, x + 9, y + 22), 0, 180, fill="#f6c453", outline=INK)
    person(d, 18, 69, "#e8475f")
    for x in (64, 69, 74):
        disc(d, x, 61, 2, "#ffd9b0", INK)


@scene("99304")  # 지금 여기, 무탈한가요: 말짱해 보이는 아파트 아래 금 간 땅
def _(d):
    sky(d, "day", 72)
    cloud(d, 50, 42, 22, "#ffffff", "#c6ebf5")
    block(d, 14, 72, 16, 28, "#e8d9c0", "#96e4ee", 1)
    block(d, 34, 72, 18, 20, "#d9c0b0", "#ffd35c", 2)
    block(d, 56, 72, 16, 24, "#c6d4e8", "#ffd35c", 3)
    ground(d, 72, "#a8794a", "#6fbf5f")
    line(d, INK, 40, 73, 44, 79, 38, 84, 45, 90, 41, 98, w=2)
    line(d, INK, 44, 79, 54, 83, 60, 81)
    line(d, INK, 38, 84, 26, 88)
    d.arc((60, 82, 74, 96), 0, 360, fill="#c6ebf5", width=2)
    line(d, INK, 62, 94, 56, 98, w=2)


# ── 생각 꼬리물기 무한 반복 ──


@scene("13914")  # 나는 생각이 너무 많아: 머리에서 가지처럼 뻗어 나가는 생각 풍선
def _(d):
    bands(d, 16, Y1, ("#b9a5e8", "#cbbcf0"))
    bust(d, 44, 95, "#46a5bb", "#5c3431", "open", "flat")
    for x, y, c, r in ((18, 50, "#ffe59a", 7), (70, 48, "#f49aa8", 7), (44, 45, "#96e4ee", 6), (16, 74, "#c6f0b0", 6), (72, 72, "#ffffff", 6), (30, 60, "#ffffff", 4), (59, 60, "#ffe59a", 4)):
        line(d, INK, 44, 66, x, y)
        disc(d, x, y, r, c, INK)
    for x, y in ((18, 50), (44, 45), (72, 72)):
        dots(d, INK, (x - 2, y), (x, y), (x + 2, y))
    line(d, INK, 70, 45, 70, 48)
    dots(d, INK, (70, 51))
    heart(d, 16, 73, 1, o=None)


@scene("05699")  # 평화는 어떻게 시작되는가: 연못 위 연꽃에 앉은 작은 새
def _(d):
    bands(d, 16, 74, ("#f3d9e4", "#e4e0f3", "#cfe6f0"))
    sea(d, 74, "#7ab5c4", "#b9e0e8")
    for x, y, w in ((22, 90, 10), (68, 84, 8), (44, 86, 16)):
        oval(d, x, y, w, 3, "#6fbf5f", "#4e8a4a")
    for dx, h in ((-13, 8), (13, 8), (-8, 13), (8, 13), (0, 16)):
        poly(d, "#f7b9c4" if dx else "#ffd6dc", 44 + dx // 2, 84, 44 + dx - 3, 84 - h + 3, 44 + dx, 84 - h, 44 + dx + 3, 84 - h + 3)
    bird(d, 44, 68, "#ffffff", "#c2cad8")
    for r in (22, 28):
        d.arc((44 - r, 90 - r // 5, 44 + r, 90 + r // 4), 20, 160, fill="#e4f3f7")


@scene("10377")  # 인문학으로 만나는 마음공부: 호수에 비친 마음 모양 달
def _(d):
    bands(d, 16, 70, ("#2f3a6b", "#46508a", "#6b6fae"))
    stars(d, 377, 18, 40, 62)
    heart(d, 44, 52, 4, "#ffe7a8", None)
    mountain(d, 16, 72, 18, 16, "#3a4478", None, "#2a3363")
    mountain(d, 72, 72, 18, 20, "#3a4478", None, "#2a3363")
    ground(d, 71, "#3f5a94", "#96a9d9")
    for i in range(7):
        w = (8, 9, 8, 7, 5, 3, 1)[i]
        line(d, "#ffe7a8", 44 - w, 76 + i * 3, 44 + w, 76 + i * 3)


# ── 사람 속마음 해독 실패 ──


@scene("62252")  # 운명의 과학: 이중나선으로 이어진 갈림길을 보는 사람
def _(d):
    bands(d, 16, Y1, ("#26305a", "#33407a"))
    for i in range(24):
        y = 42 + i * 2
        a = 44 + 15 * math.sin(i * 0.42)
        b = 44 - 15 * math.sin(i * 0.42)
        if i % 3 == 0:
            line(d, "#c2cad8", a, y, b, y)
        rect(d, a - 2, y - 1, a + 1, y + 1, "#f49aa8", None)
        rect(d, b - 2, y - 1, b + 1, y + 1, "#96e4ee", None)
    ground(d, 90, "#1b2440", INK)
    person(d, 44, 94, "#f6c453")


@scene("13624")  # 도덕적 인간은 왜 나쁜 사회를 만드는가: 천사 고리를 쓴 사람의 그림자
def _(d):
    rect(d, X0, Y0, X1, Y1, "#f3dfb4", None)
    ground(d, 88, "#d9b98a", INK)
    poly(d, "#4a3a5c", 50, 90, 50, 62, 58, 50, 72, 50, 78, 62, 78, 90, o=None)
    for s in (-1, 1):
        poly(d, "#4a3a5c", 64 + s * 9, 52, 64 + s * 12, 43, 64 + s * 4, 50, o=None)
        d.rectangle((64 + s * 5 - 1, 60, 64 + s * 5 + 1, 61), fill="#e8475f")
    bust(d, 28, 92, "#ffffff", "#8a5240", "shut", "smile")
    d.arc((20, 55, 36, 61), 0, 360, fill="#d9a02a", width=2)


@scene("58842")  # 인간의 두 얼굴: 웃는 가면과 우는 가면을 겹쳐 든 손
def _(d):
    bands(d, 16, Y1, ("#5d4a90", "#7060a5"))
    for x, y, c, m in ((54, 62, "#96b5e8", 0), (34, 68, "#ffe59a", 1)):
        d.rounded_rectangle((x - 15, y - 17, x + 15, y + 17), 12, fill=c, outline=INK)
        for s in (-6, 6):
            d.pieslice((x + s - 4, y - 8, x + s + 4, y), 180, 360, fill=INK)
        if m:
            d.pieslice((x - 7, y - 2, x + 7, y + 11), 0, 180, fill="#8b2f4c", outline=INK)
        else:
            d.arc((x - 6, y + 5, x + 6, y + 15), 180, 360, fill=INK, width=2)
            poly(d, "#ffffff", x + 8, y + 1, x + 10, y + 6, x + 6, y + 6, o=None)
    rect(d, 32, 85, 36, 98, "#a8694a")


# ── 인생 의미 검색 결과 없음 ──


@scene("85342")  # 철학이 필요한 시간: 모래시계 안에서 책을 읽는 사람
def _(d):
    bands(d, 16, Y1, ("#cfe0f0", "#dfe9f3"))
    rect(d, 22, 41, 66, 46, "#a8694a")
    rect(d, 22, 92, 66, 97, "#a8694a")
    poly(d, "#ffffff", 26, 46, 62, 46, 46, 68, 62, 92, 26, 92, 42, 68)
    poly(d, "#f6c453", 33, 55, 55, 55, 45, 68, 43, 68, o=None)
    line(d, "#f6c453", 44, 68, 44, 80)
    poly(d, "#f6c453", 28, 92, 36, 84, 52, 84, 60, 92, o=None)
    person(d, 41, 86, "#8d6cda")
    book(d, 49, 86, 8)


@scene("16383")  # 성찰하는 삶: 대리석 흉상이 거울 속 자기를 바라본다
def _(d):
    room(d, "#4a3a78", "#7a5232", 82, "#554488")
    rect(d, 48, 40, 74, 78, "#f6c453")
    rect(d, 51, 43, 71, 75, "#a5c6e0")
    for x, c in ((26, "#f3f3f3"), (61, "#d3e0ee")):
        k = 0 if x == 26 else 3
        oval(d, x, 58 + k, 8 - k, 10 - k, c)
        poly(d, c, x - 5, 66, x + 5, 66, x + 10 - k, 78 - k // 2, x - 10 + k, 78 - k // 2)
        line(d, INK, x - 4, 58 + k, x - 2, 58 + k)
        line(d, INK, x + 2, 58 + k, x + 4, 58 + k)
        d.arc((x - 7 + k, 60 + k, x + 7 - k, 70), 10, 170, fill="#a9b0c0", width=2)
    rect(d, 14, 78, 38, 97, "#c2cad8")


@scene("52632")  # 철학자 16인의 인생수업: 열여섯 칸 책상 달력에 앉은 얼굴들
def _(d):
    rect(d, X0, Y0, X1, Y1, "#8d6cda", None)
    skin = ("#ffd9b0", "#e8b98a", "#f3cda8")
    for i in range(16):
        x, y = 12 + i % 4 * 17, 42 + i // 4 * 14
        rect(d, x, y, x + 14, y + 12, ("#ffe59a", "#96e4ee", "#f49aa8", "#c6f0b0")[(i + i // 4) % 4])
        oval(d, x + 7, y + 7, 4, 4, skin[i % 3])
        d.pieslice((x + 2, y + 1, x + 12, y + 11), 180, 360, fill=("#33384f", "#ffffff", "#8a5240", "#c2cad8", "#d9774a")[i % 5])
        if i % 3 == 0:
            d.pieslice((x + 3, y + 5, x + 11, y + 13), 0, 180, fill=("#ffffff", "#8a5240")[i % 2])


# ── 취미란 공백 발작 ──


@scene("96109")  # 홍차의 나날들: 찻주전자에서 따르는 홍차와 케이크 접시
def _(d):
    room(d, "#cfe6da", "#fff4dc", 82, "#bfdccd")
    oval(d, 32, 66, 14, 11, "#ffffff")
    line(d, INK, 45, 66, 52, 60, 55, 60, w=4)
    line(d, "#ffffff", 45, 66, 52, 60, 55, 60, w=2)
    d.arc((12, 58, 24, 74), 80, 280, fill=INK, width=3)
    rect(d, 26, 53, 38, 56, "#d95f78")
    disc(d, 32, 51, 2, "#d95f78", INK)
    for x, y in ((28, 66), (36, 68), (32, 62)):
        disc(d, x, y, 2, "#f49aa8")
    line(d, "#b9572a", 56, 61, 58, 76, w=2)
    d.pieslice((49, 66, 69, 88), 0, 180, fill="#ffffff", outline=INK)
    oval(d, 59, 77, 9, 2, "#b9572a")
    oval(d, 59, 90, 14, 2, "#c6ebf5")
    poly(d, "#f9c0c8", 16, 92, 30, 84, 34, 92)
    disc(d, 29, 82, 2, "#e8475f", INK)


@scene("44313")  # 퇴근길 클래식 수업: 지하철 창밖으로 흐르는 오선지
def _(d):
    rect(d, X0, Y0, X1, Y1, "#c2cad8", None)
    d.rounded_rectangle((13, 42, 75, 74), 4, fill="#26305a", outline=INK)
    for i in range(5):
        line(d, "#96a9d9", 14, 49 + i * 4, 74, 49 + i * 4)
    for x, y in ((22, 61), (34, 57), (46, 53), (58, 57), (68, 49)):
        disc(d, x, y, 2, "#ffe59a")
        line(d, "#ffe59a", x + 2, y, x + 2, y - 7)
    rect(d, X0, 82, X1, 98, "#46a5bb")
    for x in (24, 44, 64):
        line(d, INK, x, Y0, x, 80)
        d.arc((x - 3, 76, x + 3, 82), 0, 360, fill="#ffffff", width=1)
    bust(d, 44, 98, "#5d6a88", "#33384f", "shut", "smile")
    d.arc((35, 66, 53, 84), 180, 360, fill="#e8475f", width=2)


@scene("64847")  # 언제나 재즈처럼: 달밤 옥상에서 색소폰을 부는 고양이
def _(d):
    bands(d, 16, Y1, ("#1e2850", "#1e2850", "#2a3868"))
    moon(d, 62, 52, 9, "#1e2850")
    stars(d, 847, 16, 42, 76)
    block(d, 9, 98, 70, 12, "#33285a", seed=5)
    cat(d, 32, 86, "#33384f")
    line(d, INK, 45, 74, 52, 80, 56, 84, 62, 78, w=5)
    line(d, "#f6c453", 45, 74, 52, 80, 56, 84, 62, 78, w=3)
    poly(d, "#f6c453", 58, 76, 68, 74, 65, 82)
    for x, y in ((70, 66), (60, 66), (74, 78)):
        disc(d, x, y, 1, "#ffe59a")
        line(d, "#ffe59a", x + 1, y, x + 1, y - 5, x + 4, y - 4)


# ── 미술관 앞 머뭇거림 ──


@scene("31862")  # 방구석 미술관: 소파에 누워 올려다보는 벽 가득한 액자
def _(d):
    room(d, "#e4d3c0", "#a8694a", 84, "#d9c6b0")
    for x, y, w, h, c in ((13, 42, 18, 16, "#2a3868"), (35, 40, 20, 24, "#ffd98a"), (59, 43, 17, 14, "#96e4ee")):
        rect(d, x, y, x + w, y + h, "#c98a1f")
        rect(d, x + 2, y + 2, x + w - 2, y + h - 2, c)
    d.arc((16, 46, 24, 54), 0, 300, fill="#ffe59a", width=2)
    disc(d, 27, 47, 1, "#ffe59a")
    flower(d, 45, 61, "#e8475f", 11)
    flower(d, 40, 61, "#ff9f4a", 8)
    mountain(d, 67, 55, 7, 9, "#46a5bb")
    d.rounded_rectangle((12, 70, 76, 92), 5, fill="#8d6cda", outline=INK)
    d.rounded_rectangle((10, 82, 78, 94), 4, fill="#a58ae4", outline=INK)
    oval(d, 23, 77, 5, 5, "#ffd9b0")
    d.pieslice((17, 71, 29, 83), 90, 280, fill="#5c3431", outline=INK)
    d.rounded_rectangle((28, 75, 56, 82), 3, fill="#46a5bb", outline=INK)
    rect(d, 56, 77, 70, 81, "#33384f")


@scene("50448")  # 어쨌든 미술은 재밌다: 액자 밖으로 튀어나와 춤추는 물감들
def _(d):
    bands(d, 16, Y1, ("#fff4dc", "#ffe9c0"))
    rect(d, 24, 42, 64, 78, "#c98a1f")
    rect(d, 28, 46, 60, 74, "#ffffff")
    for x, y, r, c in ((36, 56, 6, "#e8475f"), (50, 52, 5, "#46a5bb"), (54, 66, 7, "#f6c453"), (40, 68, 5, "#6fbf5f"), (68, 76, 6, "#8d6cda"), (20, 80, 5, "#e8475f"), (58, 86, 5, "#46a5bb")):
        disc(d, x, y, r, c, INK)
        dots(d, INK, (x - 2, y - 1), (x + 2, y - 1), (x - 1, y + 2), (x, y + 2), (x + 1, y + 2))
    for x, y in ((68, 82), (20, 85), (58, 91)):
        line(d, INK, x - 2, y, x - 4, y + 5)
        line(d, INK, x + 2, y, x + 5, y + 4)
    line(d, "#a8694a", 30, 96, 44, 84, w=2)
    poly(d, "#e8475f", 43, 82, 48, 79, 46, 86)


@scene("17008")  # 그림이 보인다: 눈 모양 액자 속 풍경화
def _(d):
    rect(d, X0, Y0, X1, Y1, "#2a5a6a", None)
    poly(d, "#c98a1f", 11, 68, 26, 50, 44, 45, 62, 50, 77, 68, 62, 86, 44, 91, 26, 86)
    poly(d, "#c6ebf5", 16, 68, 29, 54, 44, 50, 59, 54, 72, 68, 59, 82, 44, 86, 29, 82)
    disc(d, 44, 68, 15, "#6fbf5f", INK)
    d.pieslice((29, 53, 59, 83), 180, 360, fill="#ffe59a")
    d.ellipse((29, 53, 59, 83), outline=INK)
    disc(d, 44, 67, 5, "#ff8a5c", INK)
    house(d, 38, 78, 9, 6)
    tree(d, 51, 79, 4)
    dots(d, "#ffffff", (41, 64), (42, 64))


# ── 우주 멍 금단 증상 ──


@scene("11540")  # 코스모스: 은하 소용돌이 아래 해변에 앉은 사람
def _(d):
    bands(d, 16, 84, ("#120f2e", "#1e1a48", "#2f2a68"))
    stars(d, 540, 34, 40, 80)
    for i in range(60):
        a, r = i * 0.24, 2 + i * 0.36
        for s in (0, math.pi):
            x, y = 44 + r * math.cos(a + s), 60 + r * 0.5 * math.sin(a + s)
            dots(d, ("#ffe59a", "#f49aa8", "#c0a8f8")[min(i // 20, 2)], (x, y), (x + 1, y))
    disc(d, 44, 60, 3, "#fff8d8")
    sea(d, 84, "#1c3a6a", "#4a6aa8")
    poly(d, "#8a7a9a", X0, 98, X0, 91, 40, 93, 60, 98, o=None)
    person(d, 26, 95, "#e8475f")


@scene("17359")  # 그림으로 보는 시간의 역사: 시계 문자판에서 태어나는 우주
def _(d):
    rect(d, X0, Y0, X1, Y1, "#141233", None)
    stars(d, 359, 26, 42, 95)
    disc(d, 44, 68, 25, "#2a2560", "#f6c453")
    d.ellipse((21, 45, 67, 91), outline="#f6c453")
    for a in range(12):
        u, v = math.cos(a * math.pi / 6), math.sin(a * math.pi / 6)
        line(d, "#ffe59a", 44 + 19 * u, 68 + 19 * v, 44 + 21 * u, 68 + 21 * v)
    for i, c in enumerate(("#8d6cda", "#d95f78", "#ff9f4a", "#ffe59a", "#ffffff")):
        disc(d, 44, 68, 13 - i * 3, c)
    line(d, INK, 44, 68, 44, 52, w=2)
    line(d, INK, 44, 68, 56, 74, w=2)


@scene("76116")  # 100가지 물건으로 보는 우주의 역사: 망원경, 로켓, 우주복이 놓인 진열장
def _(d):
    rect(d, X0, Y0, X1, Y1, "#1e2850", None)
    for y in (68, 95):
        rect(d, 10, y, 78, y + 3, "#a8694a")
    line(d, INK, 16, 58, 32, 48, w=6)
    line(d, "#c98a1f", 16, 58, 32, 48, w=4)
    line(d, "#c2cad8", 24, 56, 19, 67)
    line(d, "#c2cad8", 24, 56, 30, 67)
    rect(d, 48, 52, 56, 66, "#ffffff")
    poly(d, "#e8475f", 48, 52, 52, 43, 56, 52)
    for s in (-1, 1):
        poly(d, "#e8475f", 52 + s * 4, 60, 52 + s * 9, 67, 52 + s * 4, 67)
    disc(d, 52, 57, 2, "#96e4ee", INK)
    disc(d, 70, 60, 6, "#46a5bb", INK)
    line(d, INK, 70, 66, 70, 68)
    d.rounded_rectangle((14, 82, 32, 95), 3, fill="#ffffff", outline=INK)
    disc(d, 23, 78, 7, "#ffffff", INK)
    d.rounded_rectangle((18, 74, 28, 81), 2, fill="#f6c453", outline=INK)
    rect(d, 42, 82, 50, 90, "#f6c453")
    for x in (36, 53):
        rect(d, x, 83, x + 5, 89, "#46a5bb")
    d.arc((62, 78, 76, 92), 180, 360, fill="#c2cad8", width=2)
    line(d, "#c2cad8", 69, 80, 69, 95)


# ── 화분 살리기 연속 실패 ──


@scene("47125")  # 실은 나도 식물이 알고 싶었어: 시든 화분을 걱정스레 들여다보는 사람
def _(d):
    room(d, "#dff0d8", "#d9a878", 84, "#cfe6c8")
    window(d, 48, 42, 26, 24, "#b9e6f5", "#ffffff")
    bust(d, 26, 93, "#6f9f55", "#8a5240", "open", "sad")
    poly(d, "#d9774a", 52, 80, 70, 80, 67, 94, 55, 94)
    line(d, "#a89a4a", 61, 80, 60, 70, 66, 66, 70, 71, w=2)
    line(d, "#a89a4a", 60, 73, 54, 71, 52, 76, w=2)
    for x, y in ((70, 73), (52, 77)):
        oval(d, x, y, 2, 4, "#c9b45a")
    line(d, "#e8475f", 61, 60, 61, 63)
    dots(d, "#e8475f", (61, 65))


@scene("91943")  # 신갈나무 투쟁기: 바위틈에서 버티고 선 참나무와 도토리
def _(d):
    sky(d, "dawn", 80)
    mountain(d, 66, 80, 26, 22, "#8fa3bf", None, "#7488a8")
    ground(d, 80, "#8a8f9c", INK)
    poly(d, "#a9b0c0", 9, 98, 9, 86, 24, 78, 36, 84, 42, 98)
    poly(d, "#a9b0c0", 48, 98, 54, 84, 68, 80, 79, 88, 79, 98)
    tree(d, 44, 88, 17, "#7a9f3f", "#55752a", 28)
    line(d, "#8a5240", 44, 84, 38, 97, w=2)
    line(d, "#8a5240", 44, 84, 51, 98, w=2)
    for x, y in ((20, 92), (66, 92)):
        oval(d, x, y, 3, 4, "#d9a05a")
        d.pieslice((x - 4, y - 6, x + 4, y + 2), 180, 360, fill="#8a5240", outline=INK)


@scene("32898")  # 매혹하는 식물의 뇌: 화분에서 자라난 뇌 모양 나무
def _(d):
    bands(d, 16, Y1, ("#cfeee0", "#e4f7ea"))
    line(d, INK, 44, 86, 44, 66, w=5)
    line(d, "#6fbf5f", 44, 86, 44, 66, w=3)
    brain(d, 44, 57, 14, "#8fd07a")
    for s in (-1, 1):
        oval(d, 44 + s * 8, 76, 6, 3, "#6fbf5f", "#4e8a4a")
    poly(d, "#d9774a", 32, 84, 56, 84, 52, 97, 36, 97)
    rect(d, 30, 82, 58, 86, "#e8916a")
    for x, y in ((16, 50), (72, 50), (14, 70), (74, 70)):
        line(d, "#f6c453", x, y - 3, x - 2, y, x + 2, y, x, y + 3)


# ── 역사 시간 기억 상실 ──


def hanok(d, x, y, w=26):
    """기와집."""
    rect(d, x - w // 2 + 3, y - 12, x + w // 2 - 3, y, "#fff4dc")
    for k in (-1, 0, 1):
        rect(d, x + k * (w // 4) - 2, y - 9, x + k * (w // 4) + 2, y, "#d9b98a")
    poly(d, "#4a5280", x - w // 2 - 3, y - 11, x - w // 2 + 3, y - 20, x + w // 2 - 3, y - 20, x + w // 2 + 3, y - 11)


def gat(d, x, y, coat="#ffffff", face="#ffd9b0"):
    """갓 쓴 사람. y는 어깨 아래."""
    d.rounded_rectangle((x - 9, y - 12, x + 9, y + 4), 4, fill=coat, outline=INK)
    oval(d, x, y - 18, 6, 7, face)
    line(d, INK, x - 3, y - 19, x - 2, y - 19)
    line(d, INK, x + 2, y - 19, x + 3, y - 19)
    line(d, INK, x, y - 14, x, y - 9)
    rect(d, x - 5, y - 32, x + 5, y - 24, INK)
    oval(d, x, y - 24, 11, 2, INK)


@scene("06095")  # 조선의 가족, 천 개의 표정: 기와집 마당에 모인 갖가지 얼굴
def _(d):
    sky(d, "day", 74)
    hanok(d, 44, 72, 52)
    ground(d, 72, "#e8d3a0", "#c9b07a")
    gat(d, 18, 94, "#ffffff")
    for x, c, h, m in ((36, "#d95f78", "#33384f", 1), (52, "#f6c453", "#5c3431", 0), (69, "#8d6cda", "#c2cad8", 1)):
        d.rounded_rectangle((x - 7, 86, x + 7, 99), 3, fill=c, outline=INK)
        oval(d, x, 80, 6, 6, "#ffd9b0")
        d.pieslice((x - 7, 72, x + 7, 86), 185, 355, fill=h, outline=INK)
        dots(d, INK, (x - 2, 80), (x + 2, 80))
        d.arc((x - 3, 79 + (not m) * 3, x + 3, 84 + (not m) * 2), 20 + 180 * (not m), 160 + 180 * (not m), fill=INK)


@scene("40854")  # 얼굴, 사람과 역사를 기록하다: 두루마리 초상화를 그리는 붓
def _(d):
    rect(d, X0, Y0, X1, Y1, "#8a5240", None)
    for y in range(20, 98, 9):
        line(d, "#7a4638", X0, y, X1, y)
    rect(d, 20, 44, 62, 94, "#fff4dc")
    for y in (42, 92):
        rect(d, 16, y, 66, y + 4, "#c98a1f")
    gat(d, 41, 86, "#c6d4e8")
    rect(d, 62, 74, 66, 86, "#e8475f", None)
    line(d, INK, 76, 52, 60, 70, w=4)
    line(d, "#f6c453", 76, 52, 62, 68, w=2)
    poly(d, INK, 62, 66, 64, 70, 56, 76)


@scene("55773")  # 학교에서 가르쳐주지 않는 세계사 진풍경: 칠판을 찢고 나온 해적과 바이킹 배
def _(d):
    rect(d, X0, Y0, X1, Y1, "#a8694a", None)
    rect(d, 12, 38, 76, 90, "#2f6a52")
    poly(d, "#7ab8e0", 24, 60, 32, 54, 40, 57, 50, 52, 64, 60, 68, 76, 60, 86, 40, 84, 28, 86, 20, 74)
    d.rectangle((23, 76, 65, 83), fill="#2f8fa8")
    line(d, INK, 44, 58, 44, 76)
    rect(d, 34, 60, 54, 70, "#ffffff")
    for x in (37, 43, 49):
        d.rectangle((x, 61, x + 2, 69), fill="#e8475f")
    poly(d, "#8a5240", 26, 72, 30, 76, 58, 76, 62, 71, 60, 82, 30, 82)
    for x in (34, 42, 50):
        disc(d, x, 79, 2, "#f6c453", INK)
    for x in (16, 70):
        line(d, "#dfe6f5", x, 44, x + 3, 44)
    rect(d, 30, 91, 46, 94, "#fffaf0")


# ── 책상 정리 3년째 예정 ──


@scene("05114")  # 나는 단순하게 살기로 했다: 텅 빈 하얀 방에 놓인 방석 하나
def _(d):
    rect(d, X0, Y0, X1, Y1, "#f7f3ea", None)
    poly(d, "#e4dccb", X0, 98, X0, 84, 24, 76, 64, 76, X1, 84, X1, 98, o=None)
    line(d, "#c9bfa8", 24, Y0, 24, 76, 64, 76, 64, Y0)
    line(d, "#c9bfa8", X0, 84, 24, 76)
    line(d, "#c9bfa8", X1, 84, 64, 76)
    rect(d, 33, 46, 55, 66, "#ffffff")
    rect(d, 35, 48, 53, 64, "#b9e0f3")
    poly(d, "#fff3c0", 36, 78, 54, 78, 64, 92, 34, 92, o=None)
    oval(d, 46, 87, 11, 4, "#dfa03d")
    oval(d, 46, 85, 11, 4, "#f3c06a")


@scene("93079")  # 버림의 행복론: 상자에서 풍선처럼 날아가는 물건들
def _(d):
    sky(d, "mint")
    for x, y, c in ((22, 50, "#f49aa8"), (44, 46, "#ffe59a"), (66, 52, "#c0a8f8")):
        disc(d, x, y, 7, c, INK)
        dots(d, "#ffffff", (x - 3, y - 3), (x - 2, y - 3))
        line(d, INK, x, y + 7, x, y + 14)
    rect(d, 18, 64, 26, 70, "#46a5bb")
    clock(d, 44, 66, 5, (0, -2), (2, 0))
    poly(d, "#d95f78", 61, 66, 71, 66, 73, 74, 59, 74)
    ground(d, 90, "#6fbf5f", "#4e8a4a")
    rect(d, 30, 80, 58, 96, "#c49a6a")
    poly(d, "#d9b98a", 30, 80, 23, 75, 36, 75, 40, 80)
    poly(d, "#d9b98a", 58, 80, 65, 75, 52, 75, 48, 80)
    heart(d, 44, 88, 1)


@scene("41456")  # 타니아의 작은 집: 칸칸이 정리된 인형의 집 단면
def _(d):
    sky(d, "day", 92)
    ground(d, 92, "#6fbf5f", "#4e8a4a")
    poly(d, "#d95f78", 14, 56, 44, 40, 74, 56)
    rect(d, 18, 56, 70, 94, "#fff4dc")
    line(d, INK, 18, 75, 70, 75)
    line(d, INK, 44, 56, 44, 94)
    shelf(d, 20, 73, 42, 3, 8)
    for i, c in enumerate(("#f6c453", "#46a5bb", "#f49aa8", "#8fc46a")):
        rect(d, 48 + i * 5, 60, 51 + i * 5, 70, c)
    line(d, INK, 46, 60, 68, 60)
    rect(d, 21, 85, 41, 93, "#96e4ee")
    rect(d, 21, 81, 28, 86, "#ffffff")
    table_y = 86
    rect(d, 49, table_y, 66, table_y + 2, "#a8694a")
    for x in (51, 64):
        line(d, INK, x, table_y + 2, x, 93)
    flower(d, 57, table_y, "#d95f78", 5)


# ── 운동화 먼지 축적 ──


@scene("50600")  # 체육관으로 간 뇌과학자: 아령을 들어 올리는 뇌
def _(d):
    room(d, "#ffd98a", "#5d6a88", 86, "#f9cd74")
    brain(d, 44, 66, 14)
    for s in (-1, 1):
        line(d, INK, 44 + s * 13, 66, 44 + s * 21, 60, 44 + s * 21, 50, w=3)
        line(d, INK, 44 + s * 6, 79, 44 + s * 7, 91, w=3)
        line(d, INK, 44 + s * 7, 91, 44 + s * 11, 91, w=2)
        rect(d, 44 + s * 29 - 3, 42, 44 + s * 29 + 3, 56, "#33384f")
        d.rectangle((44 + s * 6 - 1, 69, 44 + s * 6, 71), fill=INK)
    line(d, "#8a96b0", 16, 49, 72, 49, w=3)
    rect(d, 34, 56, 54, 59, "#e8475f")
    d.arc((40, 70, 48, 77), 10, 170, fill=INK)


@scene("47039")  # 걷기의 재발견: 골목길을 따라 이어진 발자국과 운동화
def _(d):
    sky(d, "day", 66)
    for x, w, h, c in ((9, 20, 14, "#f3b98a"), (59, 20, 18, "#c6d4e8")):
        block(d, x, 68, w, h + 8, c, "#ffffff", 2)
    ground(d, 66, "#8fc46a", "#5f9a52")
    poly(d, "#e4d3b0", 36, 66, 52, 66, 72, 98, 16, 98)
    for i, (x, y) in enumerate(((44, 70), (47, 74), (41, 78))):
        oval(d, x, y, 1 + i // 2, 1 + i // 2, "#a89272", None)
    poly(d, "#e8475f", 26, 92, 26, 82, 34, 82, 40, 88, 50, 89, 52, 93, 52, 95, 26, 95)
    rect(d, 25, 94, 53, 97, "#ffffff")
    for x in (33, 37, 41):
        line(d, "#ffffff", x, 86 + (x - 33) // 3, x + 3, 84 + (x - 33) // 3)
    tree(d, 68, 78, 7)


@scene("86865")  # 의자의 배신: 이빨을 드러낸 사무용 의자와 물러서는 사람
def _(d):
    room(d, "#b9c6dc", "#7488a8", 86, "#aab8d0")
    d.rounded_rectangle((42, 44, 70, 72), 5, fill="#8d6cda", outline=INK)
    d.rounded_rectangle((36, 74, 72, 83), 3, fill="#a58ae4", outline=INK)
    line(d, INK, 54, 83, 54, 91, w=3)
    line(d, INK, 42, 95, 54, 90, 66, 95, w=2)
    for x in (42, 66):
        disc(d, x, 96, 2, INK)
    for x in (50, 62):
        d.pieslice((x - 4, 50, x + 4, 58), 20, 200, fill="#ffe59a", outline=INK)
        dots(d, INK, (x, 56))
    d.rectangle((47, 63, 65, 71), fill=INK)
    for x in range(48, 65, 4):
        poly(d, "#ffffff", x, 63, x + 3, 63, x + 1, 67, o=None)
    person(d, 20, 93, "#f6c453")
    line(d, "#e8475f", 27, 74, 30, 71)
    line(d, "#e8475f", 28, 79, 32, 78)


# ── 회의 중 목소리 실종 ──


@scene("29501")  # 전달의 기술: 과녁 한가운데로 날아가는 말풍선 종이비행기
def _(d):
    bands(d, 16, Y1, ("#c6ebf5", "#dff4f9"))
    for r, c in ((19, "#ffffff"), (15, "#e8475f"), (11, "#ffffff"), (7, "#e8475f"), (3, "#ffe59a")):
        disc(d, 56, 68, r, c, INK)
    poly(d, "#ffffff", 14, 82, 44, 72, 26, 92)
    poly(d, "#c6d4e8", 26, 92, 44, 72, 28, 85)
    for x, y in ((14, 92), (18, 95), (12, 88)):
        line(d, "#7ab8e0", x - 3, y, x, y - 1)
    clock(d, 20, 54, 7, (0, -4), (2, 0))


@scene("56022")  # 내 안의 겁쟁이 길들이기: 무대 막 뒤에 숨은 작은 유령과 마이크
def _(d):
    rect(d, X0, Y0, X1, Y1, "#2a2148", None)
    poly(d, "#ffe9a8", 44, 16, 66, 90, 24, 90, o=None)
    ground(d, 88, "#a8694a", INK)
    for x in range(9, 28, 5):
        rect(d, x, Y0, x + 5, 92, "#c4475f", "#8b2f4c")
    ghost(d, 34, 82)
    rect(d, 9, Y0, 29, 92, None, None)
    line(d, INK, 58, 66, 58, 92, w=2)
    line(d, INK, 52, 92, 64, 92, w=2)
    d.rounded_rectangle((54, 54, 62, 67), 4, fill="#8a96b0", outline=INK)
    line(d, INK, 55, 60, 61, 60)


@scene("52284")  # 탄탄한 논리력: 블록을 차곡차곡 쌓아 만든 계단
def _(d):
    bands(d, 16, Y1, ("#ffe59a", "#ffefc0"))
    ground(d, 92, "#c98a1f", INK)
    colors = ("#46a5bb", "#e8475f", "#6fbf5f", "#8d6cda", "#ff9f4a")
    for i in range(4):
        for j in range(i + 1):
            x, y = 14 + i * 15, 92 - j * 11
            rect(d, x, y - 11, x + 15, y, colors[(i + j * 2) % 5])
            line(d, "#ffffff", x + 2, y - 9, x + 6, y - 9)
    person(d, 21, 80, "#33384f")
    for x, y in ((35, 63), (50, 52)):
        line(d, INK, x, y, x + 6, y - 5)
        poly(d, INK, x + 7, y - 7, x + 7, y - 2, x + 2, y - 7, o=None)


# ── 새 출발 앞 발 동동 ──


@scene("11064")  # 스튜피드: 엉뚱한 날개를 달고 언덕에서 뛰어내리는 사람
def _(d):
    sky(d, "day")
    cloud(d, 50, 84, 24, "#ffffff", "#c6ebf5")
    cloud(d, 56, 42, 20, "#ffffff", "#c6ebf5")
    poly(d, "#6fbf5f", X0, 98, X0, 74, 26, 74, 32, 98)
    line(d, INK, 48, 63, 32, 57, w=2)
    line(d, INK, 48, 63, 64, 57, w=2)
    for s in (-1, 1):
        poly(d, "#fff4dc", 48 + s * 3, 64, 48 + s * 22, 54, 48 + s * 20, 62, 48 + s * 14, 61, 48 + s * 13, 66, 48 + s * 8, 64, 48 + s * 6, 68)
    person(d, 48, 73, "#e8475f")
    d.pieslice((44, 57, 52, 65), 180, 360, fill="#f6c453", outline=INK)
    for x in (42, 46, 50):
        line(d, "#ffffff", x, 78, x, 82)


@scene("51073")  # 광고천재 이제석: 간판을 뒤집어 도시를 바꾸는 붓
def _(d):
    bands(d, 16, 88, ("#ff9f7a", "#ffc79a"))
    block(d, 9, 88, 16, 32, "#5d4a78", seed=1)
    block(d, 62, 88, 17, 26, "#4a5a88", seed=4)
    ground(d, 88, "#33384f", INK)
    for x in (32, 56):
        line(d, INK, x, 74, x, 90, w=2)
    rect(d, 22, 44, 66, 74, "#ffffff")
    d.rectangle((24, 46, 43, 72), fill="#f6c453")
    bulb(d, 34, 56, 7)
    line(d, INK, 74, 50, 54, 64, w=4)
    line(d, "#a8694a", 74, 50, 56, 62, w=2)
    poly(d, "#e8475f", 56, 60, 59, 65, 48, 69)
    line(d, "#e8475f", 48, 70, 60, 70, w=2)


@scene("73036")  # 슬로우 스타터: 출발선을 뒤늦게 넘는 거북이
def _(d):
    sky(d, "dawn", 74)
    sun(d, 64, 58, 7)
    ground(d, 74, "#d9774a", INK)
    for y in (81, 89):
        line(d, "#ffffff", X0, y, X1, y)
    for y in range(75, 98, 4):
        d.rectangle((24, y, 26, y + 1), fill="#ffffff")
        d.rectangle((27, y + 2, 29, y + 3), fill="#ffffff")
    d.pieslice((30, 68, 58, 98), 180, 360, fill="#6f9f55", outline=INK)
    for x in (37, 44, 51):
        line(d, "#4e7a3a", x, 72, x - 2, 82)
    line(d, INK, 30, 83, 58, 83)
    oval(d, 62, 78, 5, 4, "#a5d380")
    dots(d, INK, (64, 77))
    for x in (36, 52):
        rect(d, x - 3, 84, x + 2, 88, "#a5d380")
    flag(d, 16, 74, 20)


# ── 시간 도둑 검거 실패 ──


@scene("75169")  # 원씽: 줄지어 선 도미노의 첫 조각을 미는 손가락
def _(d):
    bands(d, 16, Y1, ("#ffb86a", "#ffd090"))
    ground(d, 90, "#8a4d12", INK)
    for i in range(5):
        x, h = 30 + i * 10, 14 + i * 6
        rect(d, x, 90 - h, x + 5, 90, "#ffffff" if i else "#e8475f")
        dots(d, INK, (x + 2, 90 - h + 4), (x + 3, 90 - h + 4), (x + 2, 84), (x + 3, 84))
    d.rounded_rectangle((9, 78, 28, 83), 2, fill="#ffd9b0", outline=INK)
    d.rounded_rectangle((4, 78, 18, 92), 3, fill="#ffd9b0", outline=INK)


@scene("10748")  # 시간전쟁: 방패를 들고 시계 괴물과 맞서는 사람
def _(d):
    bands(d, 16, Y1, ("#5d3a5c", "#7a4a6a", "#a8627a"))
    ground(d, 90, "#33234a", INK)
    clock(d, 58, 62, 16, (0, -9), (7, 4), "#fff4dc")
    for x in (52, 64):
        d.rectangle((x - 1, 58, x + 1, 60), fill="#e8475f")
        line(d, INK, x - 3, 55 + (x > 58) * 0, x + 3, 56)
    for s in (-1, 1):
        line(d, INK, 58 + s * 9, 76, 58 + s * 10, 90, w=3)
    person(d, 24, 92, "#46a5bb")
    poly(d, "#f6c453", 28, 78, 36, 78, 36, 86, 32, 91, 28, 86)
    line(d, "#dfe6f5", 20, 84, 14, 72, w=2)


@scene("30276")  # 디지털 세상에서 집중하는 법: 알림이 쏟아지는 휴대폰을 덮은 유리 덮개
def _(d):
    room(d, "#cfe0f0", "#a8694a", 84, "#c0d4e8")
    d.pieslice((20, 44, 68, 110), 180, 360, fill="#e4f3f9", outline=INK)
    d.rectangle((20, 77, 68, 90), fill="#e4f3f9")
    line(d, INK, 20, 77, 20, 91)
    line(d, INK, 68, 77, 68, 91)
    disc(d, 44, 42, 3, "#c98a1f", INK)
    phone(d, 44, 88, 14, 26, "#46a5bb")
    for x, y, c in ((29, 66, "#e8475f"), (58, 62, "#f6c453"), (30, 80, "#8d6cda"), (59, 78, "#6fbf5f")):
        disc(d, x, y, 3, c, INK)
        dots(d, "#ffffff", (x, y - 1), (x, y + 1))
    rect(d, 15, 90, 73, 95, "#8a5240")


# ── 남은 표지: 드라마 정주행 완료 ~ 비 오는 날 ──


@scene("56743")  # 그리고 산이 울렸다: 골짜기로 메아리가 번지는 산과 연 날리는 아이
def _(d):
    sky(d, "dusk", 80)
    mountain(d, 26, 80, 24, 34, "#8a5a8c", "#ffe3da", "#6d4473")
    mountain(d, 62, 80, 26, 40, "#7a4c80", "#ffe3da", "#5f3a68")
    for r in (6, 11, 16):
        d.arc((44 - r, 62 - r, 44 + r, 62 + r), 200, 340, fill="#ffe7a8")
    ground(d, 80, "#c9804a", INK)
    person(d, 34, 92, "#46a5bb")
    person(d, 43, 92, "#e8475f")
    line(d, "#ffffff", 46, 84, 50, 70, 44, 58)
    poly(d, "#e8475f", 44, 46, 49, 52, 44, 58, 39, 52)


@scene("48975")  # 아쿠아리움이 문을 닫으면: 불 꺼진 수조의 문어와 대걸레를 든 사람
def _(d):
    room(d, "#1c3350", "#33476a", 88)
    rect(d, 13, 42, 58, 86, "#5d6a88")
    rect(d, 15, 44, 56, 84, "#2f8fa8")
    for x, y in ((22, 50), (50, 56), (47, 49), (20, 62)):
        disc(d, x, y, 1, "#c6ebf5")
    for i, x in enumerate((24, 29, 34, 39, 44)):
        line(d, INK, 34 + (x - 34) // 2, 68, x, 76, x + (3 if i > 2 else -3), 80, w=4)
        line(d, "#e8734f", 34 + (x - 34) // 2, 68, x, 76, x + (3 if i > 2 else -3), 80, w=2)
    oval(d, 34, 62, 9, 9, "#e8734f")
    for x in (30, 38):
        disc(d, x, 63, 2, "#ffffff", INK)
        dots(d, INK, (x, 63))
    person(d, 68, 94, "#f6c453", "#c2cad8")
    line(d, "#a8694a", 74, 74, 74, 92, w=2)
    d.rectangle((71, 92, 77, 95), fill="#fff4dc", outline=INK)


@scene("49901")  # 바람을 만드는 사람: 초원에서 말을 타고 바람을 가르는 사람
def _(d):
    sky(d, "gold", 76)
    for y, x in ((44, 12), (52, 40), (60, 16), (66, 50)):
        d.arc((x, y - 6, x + 22, y + 4), 200, 340, fill="#ffffff")
        line(d, "#ffffff", x + 8, y + 4, x + 24, y + 4)
    ground(d, 76, "#c9a24a", INK)
    grass(d, 82, "#8a6a2a", 20)
    oval(d, 44, 78, 12, 6, "#8a5240")
    poly(d, "#8a5240", 52, 76, 58, 64, 66, 68, 65, 72, 60, 72, 56, 80)
    line(d, INK, 53, 74, 58, 63, w=2)
    line(d, INK, 32, 76, 25, 72, w=2)
    for x, k in ((35, -4), (39, 3), (49, -3), (53, 4)):
        line(d, INK, x, 82, x + k, 92, w=2)
    person(d, 44, 76, "#e8475f")
    poly(d, "#d95f78", 42, 64, 30, 60, 32, 68)


@scene("28057")  # 바느질하는 여자: 등잔 아래 천에 꽃을 꿰매는 손
def _(d):
    bands(d, 16, Y1, ("#4a2a3a", "#5d3546", "#704152"))
    rect(d, 14, 60, 74, 95, "#fff4dc")
    for y in (64, 91):
        for x in range(17, 73, 4):
            line(d, "#d95f78", x, y, x + 1, y)
    for a in range(5):
        disc(d, 34 + 5 * math.cos(a * 1.257), 78 + 5 * math.sin(a * 1.257), 3, "#f49aa8", "#d95f78")
    disc(d, 34, 78, 2, "#f6c453")
    line(d, "#4e8a4a", 40, 82, 46, 86, 52, 84)
    line(d, "#d95f78", 52, 84, 60, 72, 58, 62)
    line(d, "#dfe6f5", 58, 74, 66, 66, w=2)
    d.rounded_rectangle((61, 54, 82, 64), 4, fill="#ffd9b0", outline=INK)
    d.rounded_rectangle((60, 62, 72, 67), 2, fill="#ffd9b0", outline=INK)
    candle(d, 20, 58, 10)
    oval(d, 20, 59, 6, 2, "#c98a1f")


@scene("89519")  # 소년은 철들지 않는다: 골목에서 굴렁쇠를 굴리는 아이
def _(d):
    sky(d, "gold", 78)
    for x, c in ((9, "#c98a5e"), (58, "#b87850")):
        rect(d, x, 56, x + 21, 82, c)
        for y in range(60, 82, 5):
            line(d, "#8a5240", x + 1, y, x + 20, y)
        poly(d, "#5d6a88", x - 3, 56, x + 3, 49, x + 19, 49, x + 25, 56)
    ground(d, 82, "#d9b070", INK)
    disc(d, 52, 85, 8, None, INK)
    disc(d, 52, 85, 7, None, "#8a5240")
    line(d, "#8a5240", 40, 82, 46, 86, w=2)
    person(d, 36, 92, "#ffffff", "#33384f")
    d.rectangle((33, 87, 39, 89), fill="#46a5bb")
    sun(d, 44, 62, 5, "#ff9f4a", False)


@scene("61355")  # 그때, 우리 할머니: 은비녀 할머니와 귤이 놓인 아랫목
def _(d):
    room(d, "#f2cfa4", "#c98a4a", 84, "#eac294")
    rect(d, 53, 43, 74, 64, "#a8694a")
    d.rectangle((55, 45, 72, 62), fill="#fffaf0")
    for x in (60, 66):
        line(d, "#a8694a", x, 45, x, 62)
    line(d, "#a8694a", 55, 53, 72, 53)
    bust(d, 34, 88, "#f49aa8", "#dfe6f5", "shut", "smile")
    disc(d, 45, 62, 4, "#dfe6f5", INK)
    line(d, "#9aa9b8", 40, 60, 51, 64, w=2)
    poly(d, "#fffaf0", 30, 77, 34, 84, 38, 77)
    d.rounded_rectangle((12, 86, 56, 99), 4, fill="#d95f78", outline=INK)
    for x in range(17, 54, 8):
        disc(d, x, 92, 1, "#ffe7a8")
    for x, y in ((63, 90), (70, 90), (66, 85)):
        disc(d, x, y, 3, "#ff9f4a", INK)
        dots(d, "#4e8a4a", (x, y - 3))


@scene("18257")  # 광장시장 이야기: 천막 아래 김이 오르는 빈대떡 좌판
def _(d):
    room(d, "#5c3a48", "#8a6a5a", 90)
    for i in range(9):
        d.rectangle((9 + i * 8, 40, 16 + i * 8, 47), fill="#e8475f" if i % 2 else "#fff4dc")
        d.pieslice((9 + i * 8, 43, 16 + i * 8, 51), 0, 180, fill="#e8475f" if i % 2 else "#fff4dc")
    line(d, INK, X0, 40, X1, 40)
    for x in (22, 44, 66):
        line(d, INK, x, 48, x, 53)
        disc(d, x, 55, 3, "#ffe59a", "#f6c453")
    bust(d, 44, 86, "#6fbf5f", "#33384f", "open", "smile")
    rect(d, 11, 80, 77, 96, "#a8694a")
    d.rectangle((12, 81, 76, 83), fill="#d9986a")
    for x in (22, 44, 66):
        oval(d, x, 79, 9, 3, "#33384f")
        oval(d, x, 78, 7, 2, "#f6c453")
        dots(d, "#4e8a4a", (x - 3, 78), (x + 2, 77), (x + 4, 78))
    for x in (18, 25, 63, 70):
        steam(d, x, 74)


@scene("73296")  # 이상 씨, 봄이 그렇게 좋아요?: 벚꽃 아래 중절모를 쓴 옛 문인
def _(d):
    sky(d, "rose", 86)
    ground(d, 86, "#a5d380", INK)
    line(d, INK, 68, 88, 66, 74, 50, 60, w=5)
    line(d, "#8a5240", 68, 88, 66, 74, 50, 60, w=3)
    for x, y, r in ((49, 56, 7), (59, 53, 8), (70, 58, 9), (64, 65, 6), (74, 68, 5)):
        disc(d, x, y, r, "#ffc4d4", "#f49aa8")
    for i in range(12):
        dots(d, "#ffffff" if i % 2 else "#d95f78", (12 + i * 23 % 64, 54 + i * 11 % 32))
    bust(d, 30, 94, "#5d4a3a", "#33384f", "open", "smile")
    oval(d, 30, 69, 13, 2, "#8a6a4a")
    d.rounded_rectangle((22, 59, 38, 69), 3, fill="#8a6a4a", outline=INK)
    line(d, INK, 23, 67, 37, 67)
    for x in (26, 34):
        d.ellipse((x - 3, 72, x + 3, 78), outline=INK)


@scene("00210")  # 시를 잊은 그대에게: 교실 칠판에서 떠오르는 나비와 꽃
def _(d):
    room(d, "#e8d4a8", "#a8694a", 88)
    rect(d, 12, 42, 76, 74, "#a8694a")
    rect(d, 14, 44, 74, 72, "#2f7a5c")
    for y, w in ((49, 22), (54, 16), (59, 25), (64, 12)):
        line(d, "#d2efe0", 19, y, 19 + w, y)
    for x, y, c in ((54, 65, "#f6c453"), (61, 52, "#f49aa8"), (68, 66, "#ffffff")):
        for s in (-1, 1):
            oval(d, x + s * 3, y - 1, 3, 3, c)
            oval(d, x + s * 2, y + 3, 2, 2, c)
        line(d, INK, x, y - 3, x, y + 4)
    rect(d, 12, 74, 76, 76, "#8a5240")
    rect(d, 28, 84, 60, 97, "#c98a4a")
    book(d, 44, 84, 12, edge="#d95f78")


@scene("00905")  # 우리가 보낸 순간: 날마다 한 장씩 빨랫줄에 넌 글과 사진
def _(d):
    sky(d, "mint", 86)
    ground(d, 86, "#6fbf5f", INK)
    grass(d, 92, "#4e8a4a")
    for x in (12, 76):
        rect(d, x - 1, 46, x + 1, 90, "#8a5240")
    line(d, INK, 12, 50, 28, 54, 44, 55, 60, 54, 76, 50)
    for i, (x, c) in enumerate(((17, "#fffaf0"), (32, "#ffe59a"), (47, "#fffaf0"), (62, "#ffd0d8"))):
        y = 53 + (i in (1, 2)) * 2
        rect(d, x, y, x + 11, y + 17, c)
        d.rectangle((x + 4, y - 2, x + 6, y + 1), fill="#e8475f")
        if i % 2:
            sun(d, x + 5, y + 7, 2, rays=False)
            line(d, "#46a5bb", x + 2, y + 12, x + 9, y + 12)
        else:
            for k in range(4):
                line(d, "#b9a58a", x + 2, y + 4 + k * 3, x + 9 - k % 2 * 3, y + 4 + k * 3)
    cat(d, 44, 94, "#ffffff")


@scene("53161")  # 소금 성자: 염전에서 해를 등지고 소금을 미는 사람
def _(d):
    sky(d, "dusk", 66)
    sun(d, 44, 62, 9, "#ffd35c", False)
    ground(d, 66, "#e8a08a", INK)
    for y in (74, 85):
        line(d, "#ffffff", X0, y, X1, y)
    for a, b in ((36, 26), (52, 62)):
        line(d, "#ffffff", a, 66, b, 98)
    for x, y, r in ((18, 74, 6), (68, 76, 7), (20, 95, 9)):
        poly(d, "#ffffff", x - r, y, x, y - r - 2, x + r, y)
        line(d, "#c2cad8", x, y - r, x + r - 2, y - 1)
    person(d, 46, 92, "#fff4dc", "#c2cad8")
    poly(d, "#c98a4a", 38, 78, 46, 73, 54, 78)
    line(d, "#8a5240", 50, 84, 64, 92, w=2)
    line(d, INK, 60, 95, 68, 90, w=3)


@scene("60135")  # 무진기행: 안개 속 방죽길과 멈춰 선 옛 버스
def _(d):
    sky(d, "grey", 74)
    for x, h in ((14, 16), (24, 12), (68, 18), (76, 13)):
        pine(d, x, 76, h + 8, "#7f93a0", "#6f8390")
    ground(d, 76, "#7a8a78", INK)
    path(d, 50, 76, 26, "#c9c4a8")
    bus(d, 44, 86, "#5d8a78", 36)
    for y, a, b in ((56, 9, 42), (62, 34, 79), (70, 9, 30), (78, 56, 79), (90, 9, 52), (94, 40, 79)):
        d.rounded_rectangle((a, y, b, y + 3), 1, fill="#dfe6ee")
    person(d, 70, 92, "#4a5a78")


@scene("04207")  # 책읽기 좋은날: 비 갠 창가의 흔들의자와 담요, 책
def _(d):
    room(d, "#b8d8c4", "#a8694a", 86, "#accdb8")
    window(d, 12, 42, 26, 30, "#a9def0", "#ffffff")
    d.arc((13, 48, 45, 80), 200, 290, fill="#e8475f")
    d.arc((15, 50, 43, 78), 200, 290, fill="#f6c453")
    d.arc((17, 52, 41, 76), 200, 290, fill="#8d6cda")
    bars(d, 12, 42, 26, 30, "#ffffff")
    d.rounded_rectangle((52, 52, 68, 82), 4, fill="#c98a4a", outline=INK)
    rect(d, 42, 76, 68, 82, "#d95f78")
    d.arc((36, 72, 74, 95), 20, 160, fill=INK, width=2)
    for x in (45, 65):
        line(d, INK, x, 82, x, 91, w=2)
    book(d, 53, 75, 8, edge="#46a5bb")
    poly(d, "#f6c453", 59, 76, 70, 76, 70, 88, 62, 86)
    stack(d, 21, 94, 3, 8)


# ── 월급은 스쳐 갈 뿐 ~ 인생이 뭘까 ──


@scene("48001")  # 아주 경제적인 하루: 커피부터 버스까지 값표가 붙은 하루
def _(d):
    bands(d, 16, Y1, ("#8fd3ea", "#c6ebf5", "#ffe59a"))
    ground(d, 78, "#7f8aa5", INK)
    block(d, 10, 78, 15, 28, "#8d6cda", seed=2)
    block(d, 62, 78, 16, 32, "#5d8ac0", seed=1)
    for x in range(12, 78, 9):
        line(d, "#ffffff", x, 90, x + 4, 90)
    bus(d, 44, 88, "#6fbf5f", 34)
    mug(d, 36, 64, "#ffffff")
    rect(d, 28, 64, 50, 66, "#a8694a")
    line(d, INK, 39, 66, 39, 70)
    for x, y in ((56, 58), (66, 91)):
        poly(d, "#f6c453", x - 5, y, x - 2, y - 4, x + 7, y - 4, x + 7, y + 4, x - 2, y + 4)
        dots(d, INK, (x - 2, y))
        line(d, INK, x + 1, y - 1, x + 4, y - 1)
        line(d, INK, x + 1, y + 1, x + 4, y + 1)


@scene("29029")  # 경제 다반사: 찻상에 오른 동전 다식과 찻주전자
def _(d):
    room(d, "#cdbdf0", "#a8694a", 82, "#c2b0ea")
    rect(d, 12, 80, 76, 85, "#8a5240")
    for x in (18, 70):
        rect(d, x - 2, 85, x + 2, 94, "#6b4338")
    oval(d, 30, 70, 11, 9, "#6fbf9f")
    poly(d, "#6fbf9f", 39, 70, 49, 62, 50, 65, 41, 75)
    d.arc((10, 60, 24, 78), 90, 270, fill=INK, width=2)
    disc(d, 30, 60, 2, "#4e8a7a", INK)
    for i, (x, y) in enumerate(((56, 78), (66, 78), (61, 73))):
        oval(d, x, y, 5, 3, "#f6c453")
        oval(d, x, y, 2, 1, "#c98a1f", None)
    steam(d, 50, 58)
    steam(d, 54, 55)
    disc(d, 60, 52, 6, "#ffe59a", "#c98a1f")
    rect(d, 59, 51, 61, 53, "#c98a1f", None)


@scene("61000")  # 세상을 바꾼 경제학: 지구를 굴리는 톱니바퀴들
def _(d):
    bands(d, 16, Y1, ("#33235c", "#443074", "#5a4090"))
    stars(d, 31, 14, 42, 96)
    gear(d, 20, 60, 9, "#f6c453")
    gear(d, 66, 88, 9, "#e8734f")
    gear(d, 68, 54, 7, "#6fbf9f")
    gear(d, 18, 88, 7, "#96d9e4")
    earth(d, 43, 72, 18)
    for a in range(12):
        x, y = 43 + 20 * math.cos(a * math.pi / 6), 72 + 20 * math.sin(a * math.pi / 6)
        d.rectangle((x - 1, y - 1, x + 1, y + 1), fill="#c2cad8")


@scene("01095")  # 시간은 어떻게 돈이 되었는가?: 모래 대신 동전이 떨어지는 모래시계
def _(d):
    bands(d, 16, Y1, ("#4a3190", "#5f44a8", "#7a5cc0"))
    ground(d, 92, "#33235c", INK)
    for y in (46, 88):
        rect(d, 25, y, 63, y + 4, "#c98a4a")
    poly(d, "#dcecf8", 29, 50, 59, 50, 46, 69, 59, 88, 29, 88, 42, 69)
    poly(d, "#8fd3ea", 33, 55, 55, 55, 45, 68, 43, 68, o=None)
    for x, y in ((44, 72), (44, 78), (37, 85), (44, 85), (51, 85), (41, 82), (48, 82)):
        oval(d, x, y, 3, 2, "#f6c453", "#8a4d12")
    for x in (27, 61):
        line(d, "#8a5240", x, 50, x, 88, w=2)


@scene("60246")  # 영악한 경제학: 신문 뒤에서 꼬리를 드러낸 여우
def _(d):
    room(d, "#a5c8a0", "#8a5240", 88, "#98bc94")
    line(d, INK, 60, 90, 74, 86, 73, 70, 66, 66, w=8)
    line(d, "#e8734f", 60, 90, 74, 86, 73, 70, 66, 66, w=6)
    disc(d, 67, 66, 3, "#ffffff")
    for s in (-1, 1):
        poly(d, "#e8734f", 41 + s * 12, 60, 41 + s * 11, 43, 41 + s * 2, 53)
    oval(d, 41, 60, 14, 11, "#e8734f")
    for x in (35, 47):
        line(d, INK, x - 3, 58, x, 60, x + 2, 57)
    paper(d, 17, 65, 65, 94, 1)
    d.rectangle((21, 69, 40, 72), fill=INK)
    for y in (77, 81, 85, 89):
        line(d, "#b9a58a", 20, y, 39, y)
    line(d, INK, 41, 65, 41, 94)
    line(d, "#e8475f", 45, 88, 50, 82, 55, 85, 62, 72, w=2)
    for x in (17, 65):
        oval(d, x, 80, 3, 4, "#33384f")


@scene("14475")  # 경제학 멘토링: 칠판 그래프를 짚어 주는 부엉이 선생
def _(d):
    room(d, "#e4d8f8", "#8a5240", 88)
    rect(d, 11, 42, 56, 80, "#a8694a")
    rect(d, 13, 44, 54, 78, "#2f5d50")
    line(d, "#ffffff", 19, 48, 19, 73, 50, 73)
    line(d, "#f6c453", 22, 52, 45, 70, w=2)
    line(d, "#f49aa8", 22, 70, 45, 52, w=2)
    disc(d, 33, 61, 2, "#ffffff")
    oval(d, 66, 80, 10, 13, "#a8694a")
    oval(d, 66, 84, 6, 8, "#f2cfa4")
    for s in (-1, 1):
        poly(d, "#a8694a", 66 + s * 9, 66, 66 + s * 8, 58, 66 + s * 2, 65)
        disc(d, 66 + s * 4, 70, 4, "#ffffff", INK)
        dots(d, INK, (66 + s * 4, 70), (66 + s * 4, 71))
    poly(d, "#f6c453", 64, 73, 68, 73, 66, 77)
    line(d, INK, 57, 78, 38, 63, w=2)


@scene("63693")  # 엉망진창 나라의 앨리스: 거꾸로 선 집과 하늘로 솟는 길
def _(d):
    bands(d, 16, Y1, ("#f49aa8", "#ffc4d4", "#c0a8f8"))
    for i in range(6):
        for j in range(3):
            if (i + j) % 2:
                d.rectangle((9 + i * 12, 84 + j * 5, 20 + i * 12, 88 + j * 5), fill="#4a3190")
    line(d, INK, X0, 84, X1, 84)
    poly(d, "#f6c453", 20, 84, 30, 84, 38, 66, 56, 56, 79, 58, 79, 52, 53, 49, 31, 61)
    rect(d, 14, 48, 32, 60, "#fff4dc")
    poly(d, "#46a5bb", 11, 60, 35, 60, 23, 71)
    rect(d, 20, 49, 24, 55, "#a8694a")
    clock(d, 68, 74, 8, (-4, 2), (3, 4))
    person(d, 48, 94, "#46a5dd", "#f6c453")
    d.rectangle((46, 87, 50, 91), fill="#ffffff")
    for x, y in ((13, 79), (52, 72)):
        poly(d, "#e8475f", x, y - 5, x + 4, y, x, y + 5, x - 4, y)


@scene("70066")  # 느리게 사는 것의 의미: 나뭇잎 위를 가는 달팽이
def _(d):
    sky(d, "mint", Y1)
    sun(d, 64, 50, 6, "#ffd35c", False)
    poly(d, "#4e8a4a", 9, 88, 24, 78, 52, 76, 79, 84, 60, 95, 30, 96)
    line(d, "#a5d380", 12, 88, 40, 85, 76, 84)
    for x in (28, 42, 56):
        line(d, "#a5d380", x, 86, x - 6, 80)
        line(d, "#a5d380", x, 86, x - 4, 93)
    d.rounded_rectangle((24, 76, 62, 83), 3, fill="#f2cfa4", outline=INK)
    d.rounded_rectangle((55, 66, 62, 82), 3, fill="#f2cfa4", outline=INK)
    d.rectangle((54, 78, 60, 82), fill="#f2cfa4")
    for x in (56, 62):
        line(d, INK, x, 67, x + 1, 60)
        disc(d, x + 1, 59, 1, INK)
    disc(d, 39, 67, 12, "#d9774a", INK)
    for r, c in ((9, "#8a4d12"), (6, "#8a4d12"), (3, "#8a4d12")):
        d.arc((39 - r, 67 - r, 39 + r, 67 + r), 0, 300, fill=c)


@scene("95182")  # 뇌 이야기: 자전거를 탄 뇌
def _(d):
    sky(d, "day", 86)
    cloud(d, 14, 44, 16, "#ffffff", "#c6ebf5")
    ground(d, 88, "#8d6cda", INK)
    for x in (28, 60):
        d.ellipse((x - 9, 74, x + 9, 92), outline=INK, width=2)
        disc(d, x, 83, 1, INK)
    line(d, "#e8475f", 28, 83, 38, 72, 55, 72, 44, 84, 28, 83, w=2)
    line(d, "#e8475f", 38, 72, 44, 84, w=2)
    line(d, "#e8475f", 60, 83, 54, 66, w=2)
    line(d, INK, 51, 66, 58, 65, w=2)
    line(d, INK, 41, 68, 44, 84, 48, 85, w=2)
    line(d, INK, 48, 62, 55, 66, w=2)
    brain(d, 41, 58, 12)
    for x in (39, 47):
        disc(d, x, 58, 2, "#ffffff", INK)


@scene("01970")  # 불안 버리기: 검은 뭉치를 상자에 넣고 뚜껑을 닫는 사람
def _(d):
    room(d, "#ffe59a", "#c98a4a", 84, "#ffdc84")
    bust(d, 30, 86, "#8d6cda", "#5c3431", "open", "smile")
    rect(d, 46, 74, 74, 95, "#c98a5e")
    d.rectangle((58, 75, 62, 94), fill="#f2cfa4")
    disc(d, 60, 68, 8, "#33384f", INK)
    for a in range(9):
        line(d, INK, 60 + 7 * math.cos(a * 0.7), 68 + 7 * math.sin(a * 0.7), 60 + 11 * math.cos(a * 0.7 + 0.2), 68 + 11 * math.sin(a * 0.7 + 0.2))
    for x in (57, 63):
        d.rectangle((x, 66, x + 1, 67), fill="#ffffff")
    rect(d, 45, 75, 75, 79, "#a8694a")
    poly(d, "#d9986a", 44, 60, 70, 46, 73, 51, 47, 65)
    line(d, INK, 41, 80, 47, 66, w=4)
    line(d, "#8d6cda", 41, 80, 46, 68, w=2)


@scene("65000")  # 잡동사니로부터의 자유: 짐 더미 위 새장을 열고 날아가는 새
def _(d):
    sky(d, "violet", 86)
    ground(d, 86, "#4a3190", INK)
    suitcase(d, 24, 92, "#c98a4a", 24, 14)
    rect(d, 40, 78, 62, 92, "#e8734f")
    clock(d, 68, 86, 7)
    stack(d, 27, 76, 2, 9)
    mug(d, 49, 78, "#6fbf5f", False)
    d.rounded_rectangle((24, 44, 44, 68), 6, fill="#6a55ae", outline="#f6c453")
    for x in (28, 32, 36):
        line(d, "#f6c453", x, 45, x, 67)
    rect(d, 22, 67, 46, 69, "#f6c453")
    line(d, "#f6c453", 44, 52, 51, 49, 51, 63, 44, 66)
    fly(d, 63, 50, 7, "#ffffff")
    for x, y in ((52, 56), (56, 59)):
        dots(d, "#ffffff", (x, y), (x + 1, y))


@scene("05784")  # 단순한 뇌 복잡한 나: 머릿속 단추 하나와 엉킨 실
def _(d):
    bands(d, 16, Y1, ("#96d9e4", "#b8e8ee", "#d8f6fa"))
    d.rounded_rectangle((20, 84, 58, 104), 6, fill="#8d6cda", outline=INK)
    rect(d, 33, 76, 46, 88, "#ffd9b0")
    d.rounded_rectangle((17, 44, 56, 80), 14, fill="#ffd9b0", outline=INK)
    poly(d, "#ffd9b0", 55, 60, 61, 67, 55, 69)
    line(d, "#ffd9b0", 55, 61, 55, 68, w=2)
    d.rectangle((48, 58, 49, 61), fill=INK)
    line(d, INK, 48, 73, 53, 72)
    disc(d, 33, 58, 7, "#9aa9b8", INK)
    disc(d, 33, 57, 4, "#e8475f", INK)
    r = random.Random(4)
    p = [(70 + r.randint(-8, 8), 58 + r.randint(-12, 12)) for _ in range(18)]
    line(d, "#4a3190", 43, 58, *[v for q in p for v in q])


@scene("11168")  # 오래된 연장통: 돌도끼와 뼈가 든 공구함
def _(d):
    bands(d, 16, Y1, ("#8a5a3a", "#a87048", "#c98a5e"))
    for x, y in ((18, 48), (62, 46), (70, 58)):
        d.arc((x - 5, y - 3, x + 5, y + 5), 180, 350, fill="#6b4338")
        line(d, "#6b4338", x - 4, y + 2, x - 5, y + 6)
        line(d, "#6b4338", x + 4, y + 2, x + 4, y + 6)
    line(d, INK, 30, 82, 24, 54, w=5)
    line(d, "#d9986a", 30, 82, 24, 54, w=3)
    poly(d, "#9aa9b8", 14, 50, 32, 48, 34, 58, 18, 62)
    line(d, INK, 54, 80, 60, 58, w=5)
    line(d, "#fff4dc", 54, 80, 60, 58, w=3)
    for x in (58, 62):
        disc(d, x, 56, 2, "#fff4dc", INK)
    poly(d, "#c2cad8", 42, 52, 47, 64, 44, 80, 39, 80, 37, 64)
    rect(d, 14, 76, 74, 95, "#e8475f")
    d.rectangle((15, 77, 73, 79), fill="#f49aa8")
    rect(d, 39, 81, 49, 88, "#f6c453")


@scene("56150")  # 생각에 관한 생각: 토끼와 거북이가 나란히 사는 머릿속
def _(d):
    bands(d, 16, Y1, ("#5f44a8", "#7a5cc0", "#9a7ed8"))
    for s, c in ((180, "#ffd0a0"), (0, "#a9def0")):
        d.pieslice((14, 42, 74, 100), s - 90, s + 90, fill=c, outline=INK)
    line(d, INK, 44, 42, 44, 98, w=2)
    oval(d, 29, 76, 8, 6, "#ffffff")
    oval(d, 35, 68, 5, 5, "#ffffff")
    for x in (33, 36):
        rect(d, x - 1, 54, x + 1, 64, "#ffffff")
    dots(d, INK, (37, 67))
    for y in (68, 73, 78):
        line(d, "#e8734f", 16, y, 20, y)
    d.pieslice((49, 67, 67, 89), 180, 360, fill="#6f9f55", outline=INK)
    line(d, INK, 49, 78, 67, 78)
    oval(d, 69, 74, 3, 3, "#a5d380")
    dots(d, INK, (70, 73))
    for x in (53, 62):
        rect(d, x, 79, x + 2, 82, "#a5d380")


@scene("44808")  # 보이지 않는 영향력: 사람들 머리 위 투명한 실을 쥔 손
def _(d):
    sky(d, "teal", 84)
    ground(d, 84, "#164a60", INK)
    d.rounded_rectangle((30, 40, 58, 50), 4, fill="#dff4fa", outline="#96d9e4")
    for x in (31, 38, 45, 52):
        d.rounded_rectangle((x, 46, x + 5, 55), 2, fill="#dff4fa", outline="#96d9e4")
    for i, x in enumerate((16, 30, 44, 58, 72)):
        line(d, "#dff4fa", 34 + i * 5, 55, x, 76)
        person(d, x, 92, "#e8475f" if i != 3 else "#f6c453")
        d.pieslice((x - 5, 73, x + 5, 81), 180, 360, fill="#e8475f" if i != 3 else "#33384f", outline=INK)


@scene("09323")  # 거짓말하는 착한 사람들: 천사 고리 아래 코가 길어진 사람
def _(d):
    room(d, "#b8e4d2", "#8a5240", 90, "#aadac6")
    bust(d, 32, 92, "#ffffff", "#c98a4a", "open", "smile")
    oval(d, 32, 53, 9, 3, None, "#c98a1f")
    d.ellipse((24, 51, 40, 55), outline="#f6c453")
    line(d, INK, 36, 75, 62, 72, w=5)
    line(d, "#ffd9b0", 36, 75, 61, 72, w=3)
    d.ellipse((59, 64, 66, 68), fill="#6fbf5f", outline="#4e8a4a")
    line(d, "#4e8a4a", 60, 72, 62, 67)
    rect(d, 54, 84, 74, 95, "#c98a5e")
    for x, y in ((60, 82), (68, 82), (64, 78)):
        disc(d, x, y, 3, "#d9986a", INK)
        dots(d, "#5c3431", (x, y), (x - 1, y + 1))


@scene("63800")  # 상상하지 말라: 눈가리개를 벗고 보는 발자국 흔적
def _(d):
    bands(d, 16, Y1, ("#f2dcb0", "#e8cc94", "#dcbc7c"))
    for i in range(7):
        x, y = 16 + i * 8, 94 - i * 6 + i % 2 * 5
        d.ellipse((x, y - 2, x + 4, y + 1), fill="#a87048")
        dots(d, "#a87048", (x + 6, y - 2), (x + 6, y))
    disc(d, 47, 62, 15, "#d8f6fa", INK)
    disc(d, 47, 62, 17, None, "#4a3190")
    disc(d, 47, 62, 16, None, "#8d6cda")
    d.ellipse((42, 58, 54, 66), fill="#a87048")
    for x, y in ((56, 57), (57, 61), (56, 65)):
        disc(d, x, y, 1, "#a87048")
    line(d, INK, 59, 74, 72, 88, w=6)
    line(d, "#8d6cda", 59, 74, 71, 87, w=4)
    cloud(d, 11, 42, 14, "#c2cad8", "#a5b0c6")
    line(d, "#e8475f", 12, 40, 26, 52, w=2)
    line(d, "#e8475f", 26, 40, 12, 52, w=2)


@scene("57934")  # 이렇게 재미있는 책이라면: 책 미끄럼틀을 타고 내려오는 아이
def _(d):
    sky(d, "gold", 88)
    ground(d, 88, "#6fbf5f", INK)
    stack(d, 22, 88, 8, 9)
    poly(d, "#ffffff", 30, 54, 38, 55, 52, 78, 72, 84, 72, 90, 48, 86)
    line(d, "#d95f78", 30, 54, 48, 86, 72, 90, w=2)
    for x, y in ((38, 62), (43, 70), (50, 79), (60, 84)):
        line(d, "#b9a58a", x, y, x + 6, y - 2)
    person(d, 48, 74, "#46a5bb")
    line(d, INK, 45, 65, 41, 60, w=2)
    line(d, INK, 51, 65, 56, 60, w=2)
    for x, y in ((62, 56), (70, 66), (60, 72)):
        d.rectangle((x, y, x + 2, y + 2), fill="#e8475f")


@scene("38077")  # 할아버지와 함께 걷기: 들소 언덕을 바라보며 걷는 두 사람
def _(d):
    sky(d, "dawn", 78)
    hill(d, 24, 86, 30, 18, "#c9a24a")
    hill(d, 66, 88, 30, 24, "#b98a3a")
    ground(d, 84, "#a8742c", INK)
    for x, y in ((62, 62), (72, 64)):
        oval(d, x, y, 4, 3, "#5c3431", None)
        oval(d, x - 4, y + 1, 2, 2, "#5c3431", None)
        line(d, "#5c3431", x - 2, y + 3, x - 2, y + 5)
        line(d, "#5c3431", x + 2, y + 3, x + 2, y + 5)
    person(d, 30, 94, "#d95f78", "#ffffff")
    person(d, 42, 94, "#46a5bb", "#33384f")
    line(d, INK, 33, 87, 39, 88)
    line(d, "#6b4338", 23, 80, 23, 95, w=2)
    line(d, "#ffffff", 33, 78, 36, 72)
    fly(d, 24, 50, 5, "#6b4338")


@scene("93996")  # 하버드, 철학을 인터뷰하다: 대리석 흉상 앞에 놓인 마이크
def _(d):
    room(d, "#7a2f45", "#4a2a3a", 86, "#702a3e")
    for x in (13, 69):
        rect(d, x, 44, x + 7, 86, "#e8dcc8")
        line(d, "#b9a58a", x + 3, 46, x + 3, 84)
    rect(d, 30, 84, 58, 96, "#c2cad8")
    bust(d, 44, 82, "#e8eef6", "#c2cad8", "none", "flat", skin="#e8eef6")
    d.pieslice((36, 59, 52, 75), 10, 170, fill="#c2cad8", outline=INK)
    for x in (40, 48):
        line(d, INK, x - 1, 61, x + 1, 61)
    line(d, INK, 62, 92, 57, 72, w=3)
    d.rounded_rectangle((52, 64, 60, 74), 3, fill="#33384f", outline=INK)
    dots(d, "#c2cad8", (54, 66), (56, 68), (58, 66), (54, 70), (58, 70))
    bubble(d, 11, 58, 29, 68)
    dots(d, INK, (16, 63), (20, 63), (24, 63))


@scene("86327")  # 모든 것은 빛난다: 커피잔, 열쇠, 돌멩이에서 번지는 빛
def _(d):
    bands(d, 16, Y1, ("#33235c", "#4a3190", "#6a4cb0"))
    table(d, 82, "#5f44a8", "#8d6cda", "#33235c")
    for x, y, r in ((24, 76, 15), (45, 78, 12), (65, 78, 13)):
        for a in range(10):
            u, v = math.cos(a * math.pi / 5), math.sin(a * math.pi / 5)
            line(d, "#ffe59a", x + (r - 3) * u, y + (r - 3) * v, x + r * u, y + r * v)
    mug(d, 23, 82, "#f6c453")
    oval(d, 45, 80, 6, 4, "#c0a8f8")
    dots(d, "#ffffff", (43, 78), (44, 78))
    d.ellipse((59, 73, 66, 80), outline="#f6c453", width=2)
    line(d, "#f6c453", 66, 77, 73, 77, w=2)
    dots(d, "#f6c453", (70, 79), (73, 79), (70, 80), (73, 80))
    stars(d, 63, 12, 42, 62)


@scene("49131")  # 무엇이 탁월한 삶인가: 돌산을 깎아 제 모습을 만드는 조각가
def _(d):
    sky(d, "day", 88)
    ground(d, 88, "#c9b48a", INK)
    poly(d, "#dfe6f0", 34, 90, 32, 66, 40, 50, 52, 45, 62, 52, 68, 72, 70, 90)
    poly(d, "#c2cad8", 56, 90, 62, 54, 68, 72, 70, 90, o=None)
    d.rounded_rectangle((42, 51, 54, 63), 4, fill="#f4f8fc", outline=INK)
    d.rounded_rectangle((39, 63, 57, 78), 4, fill="#f4f8fc", outline=INK)
    line(d, INK, 45, 56, 45, 58)
    line(d, INK, 51, 56, 51, 58)
    line(d, INK, 46, 60, 50, 60)
    person(d, 22, 92, "#e8734f")
    line(d, "#9aa9b8", 27, 81, 36, 76, w=2)
    line(d, "#8a5240", 24, 72, 32, 70, w=2)
    rect(d, 31, 67, 35, 73, "#5d6a88")
    for x, y in ((35, 84), (30, 88), (38, 89), (33, 79)):
        dots(d, "#ffffff", (x, y), (x + 1, y))


# ── 취미가 뭐예요? ~ 역사 시간에 잤음 ──


@scene("17146")  # 자유와 황홀, 육상: 트랙 끝 허들을 넘는 선수
def _(d):
    sky(d, "day", 72)
    for i in range(24):
        disc(d, 10 + i * 3, 66 + i % 2 * 3, 1, ("#e8475f", "#f6c453", "#8d6cda", "#fff4dc")[i % 4])
    ground(d, 72, "#d9673f", INK)
    for y in (79, 88):
        line(d, "#ffffff", X0, y, X1, y)
    for x in (18, 62):
        line(d, INK, x, 80, x, 92)
        line(d, INK, x + 12, 80, x + 12, 92)
        rect(d, x - 1, 77, x + 13, 81, "#ffffff")
        d.rectangle((x + 4, 78, x + 8, 80), fill="#e8475f")
    line(d, INK, 42, 66, 56, 68, 62, 64, w=4)
    line(d, INK, 40, 66, 30, 70, 28, 62, w=4)
    line(d, INK, 45, 54, 40, 67, w=7)
    line(d, "#e8475f", 45, 54, 40, 66, w=5)
    line(d, INK, 45, 56, 53, 60, 57, 55, w=3)
    line(d, INK, 43, 56, 35, 58, 32, 53, w=3)
    disc(d, 48, 48, 4, "#ffd9b0", INK)
    d.pieslice((44, 44, 52, 51), 150, 340, fill="#5c3431")


@scene("92605")  # 버섯살이 곤충의 사생활: 버섯 집 창문으로 보이는 딱정벌레
def _(d):
    bands(d, 16, Y1, ("#1f5745", "#2f7a5c", "#4e9a6a"))
    ground(d, 90, "#5c4030", INK)
    grass(d, 92, "#6fbf5f")
    rect(d, 32, 66, 54, 92, "#fff4dc")
    d.pieslice((16, 46, 70, 92), 180, 360, fill="#e8734f", outline=INK)
    line(d, INK, 16, 69, 70, 69)
    for x, y, r in ((28, 60, 3), (42, 53, 4), (57, 60, 3)):
        disc(d, x, y, r, "#fff4dc")
    rect(d, 36, 74, 50, 84, "#ffe59a")
    oval(d, 43, 81, 4, 3, "#4a3190")
    line(d, "#c0a8f8", 43, 78, 43, 83)
    line(d, INK, 41, 78, 39, 76)
    line(d, INK, 45, 78, 47, 76)
    for x, c in ((18, "#e8475f"), (68, "#46a5bb")):
        oval(d, x, 89, 5, 4, c)
        line(d, INK, x, 85, x, 92)
        for k in (-3, 0, 3):
            line(d, INK, x + k, 93, x + k, 94)
        disc(d, x + 5, 89, 2, INK)


@scene("38159")  # 책벌레와 메모광: 쌓인 고서 위에서 붓을 든 책벌레
def _(d):
    room(d, "#e8d4a8", "#8a5240", 88, "#e0ca9a")
    for i, c in enumerate(("#46607a", "#7a5c3a", "#46607a", "#5d7a4a")):
        rect(d, 14 + i % 2 * 2, 86 - i * 6, 52 + i % 2 * 2, 92 - i * 6, c)
        d.rectangle((47 + i % 2 * 2, 87 - i * 6, 51 + i % 2 * 2, 91 - i * 6), fill="#fffaf0")
    for x, y in ((20, 63), (27, 60), (34, 62)):
        disc(d, x, y, 5, "#a5d380", INK)
    disc(d, 41, 56, 7, "#c8e8a0", INK)
    for x in (38, 45):
        d.ellipse((x - 3, 53, x + 3, 59), outline=INK)
        dots(d, INK, (x, 56))
    line(d, INK, 39, 49, 36, 45)
    line(d, INK, 43, 49, 46, 45)
    line(d, INK, 48, 60, 64, 76, w=3)
    line(d, "#d9986a", 48, 60, 62, 74)
    for i in range(4):
        x, y = 58 + i % 2 * 9, 72 + i * 5
        rect(d, x, y, x + 9, y + 7, "#fffaf0")
        line(d, INK, x + 2, y + 2, x + 6, y + 2)
        line(d, INK, x + 2, y + 4, x + 5, y + 4)


@scene("32350")  # 인형의 시간들: 선반에 나란히 앉은 곰, 나무, 헝겊 인형
def _(d):
    room(d, "#b8d8e8", "#a8694a", 88, "#aaccde")
    clock(d, 66, 54, 7)
    rect(d, 11, 86, 77, 90, "#c98a4a")
    disc(d, 21, 64, 3, "#c98a5e", INK)
    disc(d, 31, 64, 3, "#c98a5e", INK)
    oval(d, 26, 79, 8, 7, "#c98a5e")
    disc(d, 26, 69, 7, "#c98a5e", INK)
    oval(d, 26, 72, 3, 2, "#fff4dc", None)
    dots(d, INK, (23, 68), (29, 68), (26, 71))
    oval(d, 45, 78, 7, 8, "#e8475f")
    disc(d, 45, 67, 5, "#e8475f", INK)
    disc(d, 45, 68, 3, "#ffd9b0")
    dots(d, INK, (44, 68), (46, 68))
    oval(d, 45, 80, 4, 4, "#f6c453", None)
    poly(d, "#8d6cda", 58, 86, 65, 72, 72, 86)
    for x in (59, 71):
        line(d, "#e8734f", x, 69, x, 78, w=2)
    disc(d, 65, 69, 6, "#fff4dc", INK)
    d.pieslice((59, 62, 71, 74), 180, 360, fill="#e8734f", outline=INK)
    dots(d, INK, (63, 70), (67, 70))


@scene("73154")  # 명화를 결정짓는 다섯 가지 힘: 액자를 떠받친 다섯 빛깔 손
def _(d):
    room(d, "#dff4f0", "#8a5240", 90, "#d0eae6")
    rect(d, 20, 42, 68, 74, "#f6c453")
    rect(d, 23, 45, 65, 71, "#a9def0")
    sun(d, 52, 54, 4, rays=False)
    d.pieslice((22, 60, 48, 84), 200, 330, fill="#6fbf5f")
    d.rectangle((24, 66, 64, 70), fill="#4e8a4a")
    line(d, "#ffffff", 30, 70, 38, 62, 44, 66, w=2)
    for i, c in enumerate(("#e8475f", "#ff9f4a", "#6fbf5f", "#46a5dd", "#8d6cda")):
        x = 20 + i * 12
        line(d, INK, x, 98, x, 80, w=7)
        line(d, c, x, 98, x, 80, w=5)
        d.rounded_rectangle((x - 4, 73, x + 4, 81), 2, fill="#ffd9b0", outline=INK)
        for k in (-1, 2):
            line(d, "#d9a07a", x + k, 74, x + k, 77)


@scene("19398")  # 할 말 많은 미술관: 말풍선을 쏟아 내는 초상화들
def _(d):
    room(d, "#7a3a5a", "#4a2a3a", 88, "#703452")
    for x, coat, hair, bg in ((23, "#46a5bb", "#f6c453", "#c6ebf5"), (62, "#6fbf5f", "#5c3431", "#ffe59a")):
        rect(d, x - 13, 58, x + 13, 86, "#f6c453")
        rect(d, x - 11, 60, x + 11, 84, bg)
        d.pieslice((x - 10, 75, x + 10, 95), 180, 360, fill=coat, outline=INK)
        d.rectangle((x - 13, 85, x + 13, 88), fill="#f6c453")
        disc(d, x, 71, 6, "#ffd9b0", INK)
        d.pieslice((x - 7, 63, x + 7, 76), 180, 360, fill=hair, outline=INK)
        dots(d, INK, (x - 2, 71), (x + 2, 71))
        d.rectangle((x - 1, 73, x + 1, 75), fill="#8b2f4c")
    bubble(d, 11, 43, 34, 54)
    for y in (46, 49):
        line(d, INK, 14, y, 30, y)
    bubble(d, 47, 43, 73, 54, "#ffe7a8", -1)
    dots(d, INK, (54, 48), (60, 48), (66, 48), (54, 49), (60, 49), (66, 49))
    line(d, "#7a3a5a", X0, 89, X1, 89)


@scene("72458")  # 그림 속 드레스 이야기: 액자에서 치맛자락이 흘러나온 드레스
def _(d):
    room(d, "#cfe4d8", "#8a5240", 92, "#c2dacc")
    rect(d, 19, 40, 69, 84, "#c98a1f")
    rect(d, 22, 43, 66, 81, "#33475a")
    rect(d, 41, 48, 47, 54, "#ffd9b0")
    poly(d, "#e8475f", 35, 55, 40, 53, 44, 57, 48, 53, 53, 55, 49, 67, 39, 67)
    poly(d, "#e8475f", 39, 67, 49, 67, 62, 84, 72, 95, 56, 97, 40, 95, 18, 97, 26, 84)
    for a, b in ((41, 28), (44, 42), (47, 60)):
        line(d, "#a82f48", a, 69, b, 94)
    line(d, "#f6c453", 39, 67, 49, 67, w=2)
    for x in (24, 34, 44, 54, 64):
        disc(d, x, 95, 2, "#ffd0d8", "#d95f78")
    for y in (58, 61, 64):
        dots(d, "#ffe7a8", (44, y))


@scene("98278")  # 그림의 맛: 물감 팔레트에 차린 음식
def _(d):
    bands(d, 16, Y1, ("#f2cfa4", "#eac294"))
    for x in range(9, 80, 10):
        line(d, "#ffffff", x, 38, x, 98)
    oval(d, 44, 71, 31, 24, "#c98a4a")
    oval(d, 44, 70, 28, 21, "#d9a86a", None)
    disc(d, 62, 80, 4, "#eac294", INK)
    oval(d, 27, 61, 6, 5, "#ffffff")
    disc(d, 27, 61, 2, "#f6b02a")
    poly(d, "#e8475f", 40, 54, 50, 54, 45, 64)
    dots(d, "#ffe7a8", (43, 57), (47, 57), (45, 60))
    line(d, "#4e8a4a", 42, 53, 48, 53, w=2)
    disc(d, 62, 62, 5, "#6fbf5f", INK)
    disc(d, 62, 62, 2, "#c8e8a0")
    poly(d, "#f6c453", 22, 82, 36, 74, 36, 82)
    dots(d, "#c98a1f", (32, 79), (28, 80))
    d.pieslice((40, 74, 54, 90), 180, 360, fill="#e8734f", outline=INK)
    line(d, INK, 40, 82, 54, 82)
    line(d, INK, 72, 96, 76, 58, w=3)
    line(d, "#46a5bb", 72, 96, 75, 68)
    poly(d, "#8d6cda", 74, 60, 78, 60, 78, 50)


@scene("62353")  # 미술 출장: 비행기에서 내려 미술관으로 가는 여행 가방
def _(d):
    sky(d, "day", 82)
    plane(d, 28, 52)
    ground(d, 86, "#c2cad8", INK)
    rect(d, 40, 66, 76, 86, "#fff4dc")
    poly(d, "#fff4dc", 37, 66, 58, 54, 79, 66)
    for x in (43, 50, 63, 70):
        rect(d, x, 68, x + 3, 86, "#dfe6f0")
    rect(d, 55, 72, 61, 86, "#46a5bb")
    disc(d, 58, 61, 2, "#f6c453")
    suitcase(d, 25, 95, "#e8475f", 18, 14)
    rect(d, 19, 88, 23, 92, "#ffe59a")
    oval(d, 30, 91, 2, 2, "#96d9e4", None)
    person(d, 40, 96, "#8d6cda")
    line(d, INK, 37, 89, 29, 78)


@scene("96163")  # 블랙홀 강의: 빛의 고리를 두른 검은 구멍으로 휘는 별빛
def _(d):
    d.rectangle((X0, 16, X1, Y1), fill="#0e1430")
    stars(d, 96, 24, 40, 96)
    for k, c in ((0, "#d9572a"), (2, "#ff9f4a"), (4, "#ffe59a")):
        d.ellipse((14 + k, 62 + k // 2, 74 - k, 78 - k // 2), outline=c, width=2)
    disc(d, 44, 69, 17, "#ff9f4a")
    disc(d, 44, 69, 15, "#ffe59a")
    disc(d, 44, 69, 13, "#05070f")
    d.arc((14, 62, 74, 78), 0, 180, fill="#d9572a", width=2)
    d.arc((16, 63, 72, 77), 0, 180, fill="#ffb84a", width=2)
    line(d, "#c6ebf5", 12, 92, 24, 88, 32, 84)
    line(d, "#c6ebf5", 76, 44, 66, 50, 58, 56)


@scene("12872")  # 우주를 만지다: 잔물결 이는 밤하늘에 닿은 손끝
def _(d):
    bands(d, 16, Y1, ("#141c3c", "#223066", "#38509a"))
    stars(d, 128, 20, 40, 92)
    for r, c in ((22, "#4a6ac0"), (15, "#7a9ae0"), (8, "#c6dcff")):
        d.ellipse((54 - r, 62 - r // 2, 54 + r, 62 + r // 2), outline=c)
    line(d, INK, 12, 100, 34, 78, w=15)
    line(d, "#e8734f", 10, 102, 24, 88, w=13)
    line(d, "#ffd9b0", 24, 88, 35, 77, w=12)
    line(d, INK, 34, 77, 52, 64, w=6)
    line(d, "#ffd9b0", 34, 77, 51, 65, w=4)
    for x, y in ((40, 82), (36, 87)):
        d.ellipse((x - 5, y - 3, x + 3, y + 3), fill="#ffd9b0", outline=INK)
    disc(d, 54, 61, 2, "#ffffff")


@scene("47558")  # 그림 속 천문학: 이젤 그림에서 흘러나오는 토성과 혜성
def _(d):
    room(d, "#2a3868", "#5c4030", 88)
    stars(d, 47, 10, 42, 84)
    for a, b in ((30, 20), (58, 68)):
        line(d, INK, a, 80, b, 97, w=3)
    line(d, INK, 44, 80, 44, 95, w=3)
    rect(d, 22, 46, 66, 82, "#fffaf0")
    d.rectangle((25, 49, 63, 79), fill="#4a3a8a")
    d.polygon([(25, 79), (25, 70), (38, 64), (50, 72), (63, 66), (63, 79)], fill="#1c5d75")
    planet(d, 40, 58, 6, "#f6c453", "#ffe7a8", None, "#d9772a")
    line(d, "#c6ebf5", 56, 60, 76, 44, w=3)
    line(d, "#ffffff", 56, 60, 68, 50)
    disc(d, 55, 61, 3, "#ffffff", "#96d9e4")
    rect(d, 20, 82, 68, 84, "#c98a4a")
    person(d, 13, 96, "#46a5bb")


@scene("40849")  # 우주 다큐: 우주선 안을 떠다니는 양말, 샌드위치와 우주인
def _(d):
    room(d, "#c2cad8", "#8a96b0", 92, "#b2bccd")
    disc(d, 62, 56, 12, "#5d6a88", INK)
    disc(d, 62, 56, 10, "#141c3c")
    earth(d, 64, 60, 6)
    disc(d, 31, 58, 10, "#ffffff", INK)
    d.rounded_rectangle((24, 53, 39, 64), 4, fill="#ffd9b0", outline=INK)
    dots(d, INK, (29, 58), (34, 58))
    line(d, INK, 30, 62, 33, 62)
    d.rounded_rectangle((22, 67, 40, 84), 4, fill="#ffffff", outline=INK)
    rect(d, 27, 72, 35, 77, "#46a5dd")
    for a, b, u, v in ((22, 71, 13, 64), (40, 71, 49, 78), (26, 84, 19, 93), (36, 84, 43, 92)):
        line(d, INK, a, b, u, v, w=6)
        line(d, "#ffffff", a, b, u, v, w=4)
    poly(d, "#f2cfa4", 54, 88, 66, 82, 68, 92)
    line(d, "#6fbf5f", 56, 89, 67, 90)
    poly(d, "#e8475f", 68, 72, 73, 72, 73, 78, 78, 80, 77, 84, 68, 81)


@scene("10659")  # 겨우 존재하는 것들: 손바닥 위를 스쳐 가는 희미한 입자들
def _(d):
    bands(d, 16, Y1, ("#12304a", "#1c4a66", "#2a6480"))
    for a in (20, 80, 140):
        p = [(44 + 27 * math.cos(t / 6) * math.cos(math.radians(a)) - 9 * math.sin(t / 6) * math.sin(math.radians(a)), 66 + 27 * math.cos(t / 6) * math.sin(math.radians(a)) + 9 * math.sin(t / 6) * math.cos(math.radians(a))) for t in range(39)]
        for q in p[::2]:
            dots(d, "#7fc4d8", (round(q[0]), round(q[1])))
        disc(d, *map(round, p[a // 9]), 2, "#ffe59a")
    disc(d, 42, 65, 3, "#f49aa8", INK)
    disc(d, 47, 65, 3, "#96d9e4", INK)
    disc(d, 44, 69, 3, "#f6c453", INK)
    d.pieslice((20, 72, 68, 104), 0, 180, fill="#ffd9b0", outline=INK)
    for x in (20, 60):
        d.rounded_rectangle((x, 82, x + 8, 92), 3, fill="#ffd9b0", outline=INK)


@scene("87199")  # 꽃을 공부합니다: 돋보기와 이름표를 단 꽃 표본
def _(d):
    bands(d, 16, Y1, ("#fff4dc", "#f8e8c4"))
    for x, c, h in ((19, "#e8475f", 26), (35, "#8d6cda", 30), (70, "#ff9f4a", 24)):
        line(d, "#4e8a4a", x, 90, x, 90 - h, w=2)
        for a in range(6):
            disc(d, x + 5 * math.cos(a * 1.047), 90 - h + 5 * math.sin(a * 1.047), 3, c, INK)
        disc(d, x, 90 - h, 3, "#f6c453", INK)
        d.ellipse((x, 78, x + 7, 82), fill="#6fbf5f", outline="#4e8a4a")
        rect(d, x - 6, 88, x + 6, 95, "#ffffff")
        line(d, "#b9a58a", x - 4, 91, x + 3, 91)
    lens(d, 51, 60, 11, "#d8f6fa")
    for a in range(5):
        disc(d, 51 + 5 * math.cos(a * 1.257), 60 + 5 * math.sin(a * 1.257), 3, "#f49aa8")
    disc(d, 51, 60, 2, "#f6c453")


@scene("47052")  # 식물의 시간은 천천히 흐른다: 덩굴이 감아 오른 괘종시계
def _(d):
    room(d, "#d2efe0", "#8a5240", 90, "#c4e6d4")
    rect(d, 30, 44, 58, 94, "#a8694a")
    poly(d, "#a8694a", 28, 46, 44, 36, 60, 46)
    rect(d, 34, 68, 54, 90, "#5c3431")
    clock(d, 44, 57, 9, (0, -5), (-4, 1))
    line(d, "#f6c453", 44, 69, 47, 81)
    disc(d, 47, 83, 3, "#f6c453", INK)
    p = [28, 95, 26, 86, 38, 80, 56, 76, 62, 68, 58, 62, 34, 70, 26, 62, 30, 50, 24, 44]
    line(d, "#4e8a4a", *p, w=2)
    for x, y in ((25, 88), (40, 79), (60, 72), (60, 64), (36, 70), (25, 60), (29, 52), (22, 44), (50, 77)):
        oval(d, x, y, 3, 2, "#6fbf5f", "#4e8a4a")
    disc(d, 23, 43, 2, "#f49aa8", INK)
    pot(d, 70, 95)


@scene("25070")  # 씨앗의 자연사: 땅속 씨앗에서 나무까지, 바람에 나는 민들레 씨
def _(d):
    sky(d, "day", 66)
    ground(d, 66, "#8a5a3a", INK)
    d.rectangle((X0, 84, X1, Y1), fill="#6b4338")
    tree(d, 66, 66, 8)
    sprout(d, 40, 66, 7)
    for x, y, c in ((20, 78, "#f2cfa4"), (40, 76, "#f2cfa4"), (62, 80, "#d9986a")):
        oval(d, x, y, 5, 4, c)
        dots(d, "#8a5240", (x - 1, y), (x, y - 1))
    line(d, "#fff4dc", 40, 80, 38, 86, 41, 91)
    line(d, "#fff4dc", 40, 71, 40, 67)
    for u in (-9, -3, 4, 9):
        line(d, "#d9986a", 66, 67, 66 + u, 76)
    disc(d, 14, 92, 2, "#c2cad8", INK)
    disc(d, 56, 94, 3, "#c2cad8", INK)
    for x, y in ((18, 48), (30, 54), (46, 44)):
        line(d, "#ffffff", x, y, x, y + 7)
        for u in (-3, 0, 3):
            line(d, "#ffffff", x, y + 2, x + u, y - 2)
        disc(d, x, y + 8, 1, "#8a5240")


@scene("65732")  # 자연에는 이야기가 있다: 모닥불가에 모여 듣는 숲속 동물들
def _(d):
    sky(d, "night", 80)
    moon(d, 62, 58, 4, "#2a3868")
    for x, h in ((14, 34), (26, 28), (74, 32)):
        pine(d, x, 82, h, "#1f5745", "#123a30")
    ground(d, 82, "#33475a", INK)
    flame(d, 45, 92, 16)
    line(d, "#8a5240", 38, 94, 52, 91, w=3)
    line(d, "#a8694a", 38, 91, 52, 94, w=3)
    cat(d, 23, 95, "#e8734f")
    oval(d, 65, 90, 7, 6, "#c2cad8")
    disc(d, 62, 82, 5, "#c2cad8", INK)
    for x in (60, 64):
        rect(d, x - 1, 69, x + 1, 78, "#c2cad8")
    dots(d, INK, (60, 82), (63, 82))
    for x, y, c in ((40, 68, "#f6c453"), (48, 62, "#f49aa8"), (42, 55, "#96d9e4")):
        disc(d, x, y, 2, c)


@scene("80233")  # 빛을 먹는 존재들: 햇살을 향해 입 벌린 듯 잎을 펼친 식물
def _(d):
    bands(d, 16, Y1, ("#ffe59a", "#ffd97c", "#ffcb60"))
    sun(d, 66, 48, 8, "#ff9f4a", False)
    for u, v in ((40, 60), (46, 68), (52, 74)):
        for t in range(0, 10, 2):
            x, y = 60 + (u - 60) * t / 10, 54 + (v - 54) * t / 10
            line(d, "#ffffff", x, y, x - 2, y + 1, w=2)
    line(d, "#4e8a4a", 34, 92, 36, 78, 32, 66, w=3)
    d.pieslice((18, 48, 46, 76), 20, 300, fill="#6fbf5f", outline=INK)
    d.pieslice((22, 52, 42, 72), 20, 300, fill="#e8475f")
    disc(d, 27, 56, 2, "#ffffff", INK)
    for x, y, s in ((36, 84, 1), (34, 86, -1)):
        poly(d, "#6fbf5f", x, y, x + s * 10, y - 8, x + s * 18, y - 4, x + s * 8, y + 2)
        line(d, "#a5d380", x + s * 3, y - 1, x + s * 14, y - 4)
    poly(d, "#d9774a", 24, 88, 46, 88, 42, 98, 28, 98)
    line(d, "#f2b088", 26, 90, 44, 90)


@scene("85485")  # 역사는 식탁에서 이루어진다: 왕관과 투구가 마주 앉은 식탁
def _(d):
    room(d, "#7a2f45", "#5c3431", 88, "#702a3e")
    for x in (24, 64):
        line(d, "#f6c453", x, 38, x, 44)
        disc(d, x, 46, 2, "#ffe59a")
    bust(d, 22, 84, "#8d6cda", "#5c3431", "open", "flat")
    poly(d, "#f6c453", 14, 58, 14, 48, 18, 53, 22, 46, 26, 53, 30, 48, 30, 58)
    bust(d, 66, 84, "#9aa9b8", "#9aa9b8", "open", "flat")
    d.pieslice((56, 50, 76, 72), 180, 360, fill="#c2cad8", outline=INK)
    line(d, "#e8475f", 66, 50, 66, 44, 72, 42, w=3)
    rect(d, 9, 80, 79, 98, "#fff4dc")
    for x in range(12, 79, 8):
        line(d, "#e8d4a8", x, 86, x, 97)
    oval(d, 44, 79, 11, 3, "#c2cad8")
    oval(d, 44, 74, 8, 6, "#c98a4a")
    line(d, "#d9a86a", 40, 71, 45, 70)
    candle(d, 44, 67, 6)
    for x in (30, 58):
        d.pieslice((x - 3, 66, x + 3, 76), 0, 180, fill="#a82f48", outline=INK)
        line(d, INK, x, 76, x, 80)


@scene("22088")  # 음식으로 읽는 한국 생활사: 뚝배기와 놋그릇이 놓인 소반
def _(d):
    room(d, "#e8d4a8", "#c98a4a", 82, "#dfc892")
    rect(d, 54, 42, 73, 66, "#fffaf0")
    for y in (46, 50, 54, 58):
        line(d, INK, 63, y, 68, y)
        line(d, INK, 57, y, 60, y + 1)
    oval(d, 44, 80, 32, 7, "#8a5240")
    oval(d, 44, 78, 31, 6, "#a8694a", None)
    for x in (20, 68):
        line(d, INK, x, 84, x - (4 if x < 44 else -4), 97, w=4)
        line(d, "#8a5240", x, 84, x - (4 if x < 44 else -4), 96, w=2)
    d.pieslice((16, 58, 38, 82), 0, 180, fill="#5c3431", outline=INK)
    oval(d, 27, 70, 11, 3, "#e8573f")
    dots(d, "#fff4dc", (22, 70), (23, 70), (30, 71), (31, 71))
    dots(d, "#6fbf5f", (26, 69), (27, 69))
    steam(d, 24, 65)
    steam(d, 30, 63)
    d.pieslice((42, 62, 60, 82), 0, 180, fill="#f6c453", outline=INK)
    d.pieslice((43, 64, 59, 80), 180, 360, fill="#ffffff", outline=INK)
    oval(d, 66, 77, 5, 2, "#ffffff")
    d.rectangle((63, 74, 68, 76), fill="#e8475f")


@scene("93842")  # 옛그림 속 양반의 한평생: 두루마리에 이어진 아이, 어른, 노인
def _(d):
    bands(d, 16, Y1, ("#5d7a6a", "#4e6a5c"))
    rect(d, 13, 50, 75, 90, "#f2dcb0")
    for x in (11, 77):
        rect(d, x - 3, 46, x + 2, 94, "#8a5240")
        d.rectangle((x - 2, 48, x + 1, 50), fill="#f6c453")
    line(d, "#b9a58a", 16, 84, 72, 84)
    line(d, "#6f8390", 18, 66, 28, 57, 36, 64, 46, 55, 56, 65, 70, 58)
    for x, c, h in ((25, "#e8475f", "#33384f"), (45, "#ffffff", "#33384f"), (64, "#c2cad8", "#ffffff")):
        poly(d, c, x - 6, 84, x - 3, 74, x + 3, 74, x + 6, 84)
        disc(d, x, 71, 3, "#ffd9b0", INK)
        if x == 25:
            line(d, h, x - 3, 69, x + 3, 69, w=2)
        else:
            oval(d, x, 68, 7, 1, INK)
            rect(d, x - 2, 63, x + 2, 68, INK)
    line(d, "#ffffff", 64, 74, 64, 78, w=2)
    line(d, "#8a5240", 72, 74, 72, 84)
    rect(d, 17, 53, 21, 57, "#e8475f", None)


@scene("50882")  # 한국 근대의 풍경: 전차가 지나는 옛 서울 거리
def _(d):
    sky(d, "gold", 82)
    poly(d, "#5d6a88", 9, 58, 14, 52, 38, 52, 43, 58)
    rect(d, 13, 58, 39, 82, "#c98a5e")
    for x in (17, 30):
        rect(d, x, 64, x + 5, 74, "#fff4dc")
    rect(d, 60, 48, 77, 82, "#b86a5a")
    poly(d, "#4a7a78", 58, 48, 68, 38, 79, 48)
    clock(d, 68, 57, 5, (0, -2), (2, 1))
    rect(d, 65, 68, 72, 82, "#8a5240")
    ground(d, 82, "#c9b48a", INK)
    line(d, INK, X0, 46, X1, 50)
    line(d, INK, 48, 60, 44, 48)
    rect(d, 24, 64, 66, 88, "#4e8a6a")
    d.rectangle((25, 79, 65, 81), fill="#f6c453")
    for i in range(5):
        rect(d, 27 + i * 8, 67, 32 + i * 8, 76, "#ffe59a")
    rect(d, 22, 60, 68, 64, "#33384f")
    for x in (33, 57):
        disc(d, x, 89, 3, "#33384f", INK)
    line(d, "#8a7a5a", X0, 93, X1, 93)
    person(d, 74, 97, "#ffffff", "#33384f")


@scene("15058")  # 고대 로마인의 24시간: 해시계와 콜로세움의 하루
def _(d):
    sky(d, "dawn", 74)
    sun(d, 20, 58, 6)
    ground(d, 74, "#d9b070", INK)
    d.pieslice((36, 50, 84, 100), 180, 360, fill="#e8c890", outline=INK)
    d.rectangle((36, 75, X1, 84), fill="#e8c890")
    line(d, INK, 36, 75, 36, 84, X1, 84)
    for y in (64, 74):
        for x in range(42, 78, 8):
            d.rounded_rectangle((x, y, x + 4, y + 7), 2, fill="#8a5a3a")
    line(d, "#b98a4a", 38, 72, X1, 72)
    oval(d, 24, 90, 13, 6, "#dfe6f0")
    for a in range(8):
        dots(d, INK, (round(24 + 10 * math.cos(a * 0.785)), round(90 + 4 * math.sin(a * 0.785))))
    poly(d, "#c98a1f", 24, 91, 24, 80, 32, 91)
    line(d, "#7f8aa5", 24, 91, 16, 92)
    person(d, 52, 96, "#ffffff")
    line(d, "#e8475f", 50, 88, 54, 94, w=2)


# ── 책상 위 지층 발견 ~ 시간 도둑 검거 실패 ──


@scene("18440")  # 작은 집을 예찬한다: 찻잔 속에 지은 작은 집
def _(d):
    sky(d, "rose", 88)
    table(d, 88)
    d.arc((60, 66, 78, 84), 270, 100, fill=INK, width=3)
    house(d, 42, 72, 18, 14, "#fff4dc", "#e8734f")
    pine(d, 26, 72, 16)
    bush(d, 56, 72)
    d.pieslice((18, 48, 66, 92), 0, 180, fill="#ffffff", outline=INK)
    oval(d, 42, 71, 24, 3, "#a5d380")
    house(d, 42, 71, 18, 14, "#fff4dc", "#e8734f")
    line(d, "#46a5bb", 23, 80, 61, 80, w=2)
    oval(d, 42, 93, 22, 2, "#dfe6f0")
    steam(d, 48, 44)


@scene("58220")  # 단순한 것이 아름답다: 빈 방의 꽃 한 송이와 그림자
def _(d):
    room(d, "#fff4dc", "#d9b48a", 82)
    poly(d, "#ffe59a", 46, 40, 74, 40, 62, 82, 34, 82, o=None)
    line(d, "#e8d4a8", 60, 40, 48, 82, w=2)
    line(d, "#e8d4a8", 40, 60, 68, 60, w=2)
    poly(d, "#46a5bb", 26, 78, 32, 78, 35, 92, 23, 92)
    line(d, "#4e8a4a", 29, 78, 30, 62, 34, 54, w=2)
    oval(d, 26, 66, 3, 2, "#6fbf5f", "#4e8a4a")
    for a in range(5):
        disc(d, 35 + 4 * math.cos(a * 1.257), 52 + 4 * math.sin(a * 1.257), 2, "#ffffff", "#d95f78")
    disc(d, 35, 52, 2, "#f6c453")
    line(d, "#b98a5e", 36, 92, 58, 95, 66, 94, w=2)


@scene("04047")  # 소비 사회 탈출기: 쇼핑백 산을 뒤로하고 자전거로 떠나는 사람
def _(d):
    sky(d, "day", 82)
    ground(d, 82, "#a5d380", INK)
    path(d, 52, 82, 24)
    for i, (x, y, c) in enumerate(((10, 82, "#e8475f"), (22, 82, "#8d6cda"), (34, 82, "#f6c453"), (16, 68, "#46a5bb"), (28, 68, "#ff9f4a"), (22, 54, "#d95f78"))):
        d.arc((x + 2, y - 17, x + 8, y - 8), 180, 360, fill=INK)
        rect(d, x, y - 12, x + 11, y, c)
        d.rectangle((x + 3, y - 7, x + 7, y - 5), fill="#ffffff")
    for x in (52, 70):
        disc(d, x, 90, 5, None, INK)
    line(d, "#e8475f", 52, 90, 58, 83, 67, 83, 61, 91, 52, 90, w=2)
    line(d, "#e8475f", 70, 90, 66, 80, w=2)
    person(d, 60, 84, "#46a5bb")
    line(d, INK, 62, 76, 67, 79, w=2)
    rect(d, 47, 79, 54, 84, "#a8694a")


@scene("75027")  # 우리는 소박하게 산다: 텃밭 옆 긴 식탁에 둘러앉은 이웃들
def _(d):
    sky(d, "mint", 70)
    house(d, 62, 70, 20, 14)
    tree(d, 20, 70, 8)
    ground(d, 70, "#a5d380", INK)
    for x, c in ((24, "#e8475f"), (38, "#f6c453"), (52, "#8d6cda"), (64, "#46a5bb")):
        person(d, x, 84, c)
    rect(d, 15, 80, 73, 85, "#c98a4a")
    for x in (18, 68):
        rect(d, x, 85, x + 2, 95, "#8a5240")
    oval(d, 44, 78, 6, 3, "#e8734f")
    for x in (31, 58):
        rect(d, x - 1, 78, x + 1, 80, "#ffffff")
    for x in (30, 40, 50, 60):
        dots(d, "#4e8a4a", (x - 1, 91), (x + 1, 91), (x, 90))
        d.polygon([(x - 2, 92), (x + 2, 92), (x, 97)], fill="#ff9f4a")


@scene("34877")  # 신발이 내 몸을 망친다: 구두 덫을 벗고 풀밭을 디딘 맨발
def _(d):
    sky(d, "day", 80)
    ground(d, 80, "#6fbf5f", INK)
    grass(d, 95, "#4e8a4a", 24)
    for x in (20, 40):
        rect(d, x, 42, x + 9, 76, "#ffd9b0")
        d.rounded_rectangle((x, 74, x + 22, 84), 4, fill="#ffd9b0", outline=INK)
        d.rectangle((x + 1, 70, x + 8, 78), fill="#ffd9b0")
        for k in range(3):
            line(d, "#d9a07a", x + 13 + k * 3, 78, x + 13 + k * 3, 82)
        d.rectangle((x - 1, 38, x + 10, 50), fill="#46a5bb", outline=INK)
    poly(d, "#a82f48", 54, 92, 54, 84, 59, 86, 72, 92, 76, 96, 62, 96)
    line(d, INK, 55, 92, 55, 97, w=2)
    for x in range(58, 72, 4):
        poly(d, "#ffffff", x, 87 + (x - 58) // 3, x + 3, 88 + (x - 58) // 3, x + 1, 83 + (x - 58) // 3)


@scene("70181")  # 어떻게 원하는 것을 얻는가: 저울 위 사과와 별을 맞바꾸는 두 손
def _(d):
    bands(d, 16, Y1, ("#ffb86a", "#ffcf90", "#ffe3b8"))
    rect(d, 43, 52, 45, 90, "#a8694a")
    line(d, INK, 20, 56, 68, 56, w=3)
    disc(d, 44, 52, 3, "#f6c453", INK)
    for x in (20, 68):
        line(d, INK, x, 57, x - 8, 72)
        line(d, INK, x, 57, x + 8, 72)
        d.pieslice((x - 10, 64, x + 10, 80), 0, 180, fill="#f6c453", outline=INK)
    disc(d, 20, 67, 5, "#e8475f", INK)
    line(d, "#4e8a4a", 20, 62, 22, 59)
    poly(d, "#8d6cda", 68, 60, 70, 65, 75, 65, 71, 68, 73, 73, 68, 70, 63, 73, 65, 68, 61, 65, 66, 65)
    poly(d, "#8a5240", 34, 94, 44, 88, 54, 94)
    d.rounded_rectangle((5, 88, 30, 95), 3, fill="#ffd9b0", outline=INK)
    d.rounded_rectangle((58, 88, 84, 95), 3, fill="#c98a5e", outline=INK)


@scene("11026")  # 설득을 이기는 설명의 힘: 엉킨 실을 그림 하나로 푸는 사람
def _(d):
    room(d, "#ffe3b8", "#a8694a", 88)
    rect(d, 34, 43, 76, 76, "#ffffff")
    r = random.Random(11)
    line(d, "#7f8aa5", *[v for _ in range(12) for v in (r.randint(38, 48), r.randint(50, 66))])
    line(d, "#7f8aa5", 48, 59, 56, 59, w=2)
    poly(d, "#7f8aa5", 55, 55, 60, 59, 55, 63, o=None)
    house(d, 67, 68, 9, 8, "#fff4dc", "#e8475f")
    for x in (42, 68):
        line(d, INK, x, 76, x + (x > 50) * 4 - 2, 92, w=2)
    bust(d, 20, 92, "#dfa03d", "#5c3431", "open", "smile")
    line(d, INK, 30, 84, 40, 72, w=4)
    line(d, "#dfa03d", 30, 84, 38, 74, w=2)


@scene("59671")  # 성공대화론: 무대 위 마이크 앞에서 어깨를 편 사람과 청중
def _(d):
    d.rectangle((X0, 16, X1, Y1), fill="#4a2a3a")
    for x in (9, 67):
        d.rectangle((x, 38, x + 12, 80), fill="#c43a50")
        for k in (3, 7, 11):
            line(d, "#8b2f4c", x + k, 38, x + k, 80)
    poly(d, "#8a6a5a", 40, 38, 48, 38, 62, 80, 26, 80, o=None)
    rect(d, X0, 79, X1, 84, "#c98a4a")
    bust(d, 44, 78, "#46a5bb", "#5c3431", "open", "open")
    d.rectangle((X0 + 1, 80, X1 - 1, 83), fill="#c98a4a")
    line(d, INK, 57, 80, 57, 66, 52, 63, w=2)
    disc(d, 52, 62, 2, "#c2cad8", INK)
    for i in range(6):
        disc(d, 14 + i * 12, 93 + i % 2 * 2, 5, ("#33384f", "#5c3431", "#8a5240")[i % 3], INK)
        d.rectangle((9 + i * 12, 97, 19 + i * 12, 98), fill="#2a1a24")


@scene("06533")  # 옥스퍼드는 어떻게 답을 찾는가: 뾰족탑 사이 물음표 미로
def _(d):
    sky(d, "dusk", 74)
    for x, h in ((14, 26), (30, 20), (58, 20), (74, 26)):
        rect(d, x - 5, 76 - h, x + 5, 76, "#e8c890")
        poly(d, "#a8742c", x - 5, 76 - h, x, 64 - h, x + 5, 76 - h)
        rect(d, x - 1, 81 - h, x + 1, 87 - h, "#5c3a78")
    rect(d, 34, 62, 54, 76, "#e8c890")
    d.pieslice((38, 65, 50, 85), 180, 360, fill="#5c3a78", outline=INK)
    ground(d, 76, "#6fbf5f", INK)
    for x0, y0, x1, y1 in ((14, 81, 74, 82), (14, 81, 15, 96), (73, 81, 74, 96), (14, 95, 40, 96), (48, 95, 74, 96), (22, 86, 56, 87), (22, 86, 23, 91), (62, 86, 63, 96), (32, 90, 56, 91)):
        d.rectangle((x0, y0, x1, y1), fill="#2f7a5c")
    person(d, 44, 98, "#e8475f")
    disc(d, 44, 57, 6, "#ffffff", INK)
    line(d, INK, 42, 54, 45, 54, 46, 56, 44, 58)
    dots(d, INK, (44, 60))


@scene("24029")  # 협상의 심리학: 체스판을 사이에 두고 속마음이 비치는 두 사람
def _(d):
    room(d, "#5d6a88", "#4a3a3a", 88)
    bust(d, 21, 88, "#e8475f", "#33384f", "open", "smile")
    bust(d, 67, 88, "#6fbf5f", "#c98a4a", "open", "smile")
    for x in (21, 67):
        d.rounded_rectangle((x - 9, 42, x + 9, 53), 4, fill="#ffffff", outline=INK)
        dots(d, "#ffffff", (x, 55))
    heart(d, 21, 47, 1)
    disc(d, 67, 47, 3, "#f6c453", "#c98a1f")
    rect(d, 30, 82, 58, 97, "#8a5240")
    for i in range(6):
        for j in range(3):
            d.rectangle((32 + i * 4, 84 + j * 4, 35 + i * 4, 87 + j * 4), fill="#fff4dc" if (i + j) % 2 else "#5c3431")
    for x, c in ((38, "#ffffff"), (50, "#33384f")):
        poly(d, c, x - 3, 86, x - 1, 77, x + 1, 77, x + 3, 86)
        disc(d, x, 75, 2, c, INK)


@scene("84351")  # 어웨이크: 알을 깨고 눈뜬 새
def _(d):
    sky(d, "dawn", 86)
    sun(d, 44, 64, 24, "#ffe59a", False)
    ground(d, 86, "#a87048", INK)
    for x in range(20, 70, 7):
        line(d, "#6b4338", x, 92, x + 9, 87, w=2)
        line(d, "#c98a5e", x, 87, x + 9, 93, w=2)
    disc(d, 44, 66, 12, "#f6c453", INK)
    for x in (39, 49):
        disc(d, x, 64, 3, "#ffffff", INK)
        dots(d, INK, (x, 64))
    poly(d, "#e8734f", 42, 68, 46, 68, 44, 72)
    line(d, "#f6c453", 44, 54, 42, 50, w=2)
    d.pieslice((28, 62, 60, 94), 0, 180, fill="#fff4dc", outline=INK)
    poly(d, "#fff4dc", 28, 78, 32, 72, 36, 77, 40, 71, 44, 77, 48, 71, 52, 77, 56, 72, 60, 78, o=None)
    line(d, INK, 28, 78, 32, 72, 36, 77, 40, 71, 44, 77, 48, 71, 52, 77, 56, 72, 60, 78)
    poly(d, "#fff4dc", 60, 60, 66, 50, 72, 54, 70, 62, 66, 59, 64, 64)


@scene("59257")  # 창조의 탄생: 실패작 비행기 더미 옆 날아오른 한 대
def _(d):
    sky(d, "day", 84)
    cloud(d, 14, 60, 14, "#ffffff", "#c6ebf5")
    ground(d, 84, "#c9a24a", INK)
    for x, y, c in ((18, 94, "#c2cad8"), (30, 88, "#f49aa8"), (36, 95, "#a5d380"), (24, 84, "#ffe59a")):
        poly(d, c, x - 9, y, x + 7, y - 5, x + 1, y + 2)
        line(d, INK, x - 2, y - 2, x - 6, y + 4)
    person(d, 56, 95, "#dfa03d")
    line(d, INK, 58, 86, 64, 80, w=2)
    for i in range(6):
        dots(d, "#ffffff", (62 - i, 78 - i * 3), (63 - i, 78 - i * 3))
    poly(d, "#ffffff", 34, 62, 72, 50, 54, 68)
    poly(d, "#c2cad8", 48, 62, 72, 50, 52, 72)


@scene("58686")  # 드림 레시피: 꿈을 끓이는 냄비와 조리법 쪽지
def _(d):
    room(d, "#b8e4d2", "#a8694a", 84, "#aadac6")
    paper(d, 55, 44, 75, 72, 6)
    d.rectangle((63, 42, 67, 46), fill="#e8475f")
    flame(d, 32, 96, 8)
    flame(d, 24, 96, 7)
    flame(d, 40, 96, 7)
    rect(d, 14, 70, 50, 88, "#e8734f")
    d.rectangle((15, 72, 49, 74), fill="#ffb088")
    for x in (10, 50):
        rect(d, x, 74, x + 4, 78, "#33384f")
    oval(d, 32, 70, 18, 3, "#ffe59a")
    line(d, "#a8694a", 40, 70, 47, 56, w=3)
    poly(d, "#f6c453", 26, 52, 28, 57, 33, 57, 29, 60, 31, 65, 26, 62, 21, 65, 23, 60, 19, 57, 24, 57)
    moon(d, 38, 49, 4, "#b8e4d2")
    boat(d, 65, 94, "#8a5240")


@scene("84708")  # 내 인생 5년 후: 다섯 칸 계단 위에서 손 흔드는 미래의 나
def _(d):
    sky(d, "gold", Y1)
    for i, c in enumerate(("#8a4d12", "#a8642a", "#c98a1f", "#dfa03d", "#f6c453")):
        x, y = 14 + i * 13, 92 - i * 7
        rect(d, x, y, 79, 98, c)
        for k in range(i + 1):
            d.rectangle((x + 2 + k * 2, y + 3, x + 2 + k * 2, y + 6), fill="#fff4dc")
    person(d, 20, 92, "#46a5bb")
    person(d, 72, 64, "#e8475f")
    line(d, INK, 69, 56, 65, 50, w=2)
    line(d, "#ffffff", 24, 78, 34, 68, 44, 62, 56, 56)
    poly(d, "#ffffff", 55, 53, 61, 54, 57, 59, o=None)


@scene("61331")  # 우리, 독립청춘: 골목에 제 가게를 연 젊은이들
def _(d):
    sky(d, "rose", 86)
    ground(d, 86, "#c2a88a", INK)
    for i, (x, w, a) in enumerate(((10, "#fff4dc", "#e8475f"), (33, "#d2efe0", "#46a5bb"), (56, "#ffe59a", "#8d6cda"))):
        rect(d, x, 50 + i % 2 * 4, x + 22, 88, w)
        for k in range(4):
            rect(d, x + k * 6 - 1, 62, x + k * 6 + 4, 68, a if k % 2 else "#ffffff", None)
        line(d, INK, x - 1, 61, x + 23, 61)
        line(d, INK, x - 1, 69, x + 23, 69)
        rect(d, x + 3, 73, x + 11, 82, "#a9def0")
        rect(d, x + 14, 73, x + 20, 88, "#8a5240")
        rect(d, x + 5, 53 + i % 2 * 3, x + 17, 59 + i % 2, "#ffffff")
    mug(d, 20, 59, "#a8694a", False)
    for x, c in ((20, "#46a5bb"), (43, "#e8475f"), (66, "#6fbf5f")):
        person(d, x, 97, c)
        line(d, INK, x + 3, 88, x + 6, 84, w=2)


@scene("72159")  # 버리고 시작하라: 짐을 떨구며 떠오르는 열기구
def _(d):
    sky(d, "day", Y1)
    cloud(d, 58, 62, 16, "#ffffff", "#c6ebf5")
    cloud(d, 11, 82, 16, "#ffffff", "#c6ebf5")
    disc(d, 42, 58, 17, "#e8475f", INK)
    d.ellipse((34, 41, 50, 75), fill="#f6c453", outline=INK)
    d.ellipse((39, 41, 45, 75), fill="#e8475f", outline=INK)
    for a, b in ((32, 37), (52, 47)):
        line(d, INK, a, 72, b, 81)
    rect(d, 36, 80, 48, 88, "#a8694a")
    line(d, "#d9986a", 37, 83, 47, 83)
    for x, y, c in ((60, 86, "#8d6cda"), (26, 91, "#6fbf5f"), (68, 95, "#46a5bb")):
        rect(d, x - 4, y - 4, x + 4, y + 4, c)
        line(d, "#ffffff", x - 2, y - 9, x - 2, y - 6)
        line(d, "#ffffff", x + 2, y - 10, x + 2, y - 6)


@scene("02252")  # 슬로씽킹: 천천히 우러나는 찻주전자 속 전구
def _(d):
    room(d, "#e8d8b8", "#a8694a", 84)
    d.rounded_rectangle((24, 48, 60, 90), 8, fill="#e4f3f9", outline=INK)
    d.rectangle((25, 64, 59, 83), fill="#f2b85a")
    d.pieslice((25, 74, 59, 89), 0, 180, fill="#f2b85a")
    d.arc((52, 55, 76, 80), 270, 90, fill=INK, width=3)
    poly(d, "#e4f3f9", 25, 58, 12, 52, 15, 49, 25, 53)
    rect(d, 30, 44, 54, 49, "#a8694a")
    disc(d, 42, 42, 3, "#a8694a", INK)
    line(d, INK, 42, 49, 42, 60)
    bulb(d, 42, 70, 7, False)
    disc(d, 42, 70, 6, "#ffe48a")
    line(d, "#d9772a", 40, 74, 40, 70, 42, 72, 44, 70, 44, 74)
    rect(d, 20, 90, 64, 93, "#8a5240")
    clock(d, 70, 90, 6, (0, -3), (-3, 0))


@scene("66193")  # 스마트한 성공들: 해먹에 누운 사람과 스스로 도는 톱니바퀴
def _(d):
    sky(d, "day", 82)
    ground(d, 82, "#a5d380", INK)
    gear(d, 32, 54, 7, "#f6c453")
    gear(d, 47, 49, 5, "#e8734f")
    gear(d, 55, 59, 4, "#8d6cda")
    tree(d, 14, 90, 8, h=26)
    tree(d, 74, 90, 8, h=26)
    d.arc((14, 56, 74, 86), 15, 165, fill=INK, width=3)
    d.arc((14, 55, 74, 84), 15, 165, fill="#dfa03d", width=2)
    line(d, "#46a5bb", 36, 80, 56, 79, w=5)
    disc(d, 31, 76, 4, "#ffd9b0", INK)
    d.pieslice((27, 71, 35, 79), 130, 310, fill="#5c3431")
    line(d, INK, 56, 78, 63, 72, w=2)
    cup(d, 44, 97)


@scene("75213")  # 왜 기본에 집중할까: 탑의 맨 아래 주춧돌을 다지는 사람
def _(d):
    sky(d, "mint", 90)
    ground(d, 90, "#a8742c", INK)
    for i, (w, c) in enumerate(((22, "#8a96b0"), (17, "#dfa03d"), (13, "#e8734f"), (9, "#46a5bb"), (5, "#f6c453"))):
        y = 90 - i * 9
        rect(d, 50 - w, y - 9, 50 + w, y, c)
        line(d, "#ffffff", 52 - w, y - 7, 47 + w // 2, y - 7)
    person(d, 18, 95, "#8d6cda")
    line(d, INK, 21, 87, 26, 82, w=2)
    rect(d, 24, 78, 30, 83, "#a8694a")
    for x, y in ((25, 92), (30, 94), (22, 76)):
        dots(d, "#ffffff", (x, y), (x + 1, y - 1))


@scene("10690")  # 인생을 라이팅하라: 연필이 지나간 자리마다 길이 되는 공책
def _(d):
    bands(d, 16, Y1, ("#f8d58c", "#f2c468"))
    poly(d, "#fffaf0", 12, 58, 43, 54, 43, 94, 12, 97)
    poly(d, "#fffaf0", 45, 54, 76, 58, 76, 97, 45, 94)
    line(d, INK, 44, 54, 44, 95, w=2)
    for y in (64, 70, 76, 82):
        line(d, "#b9a58a", 16, y, 39 - y % 4 * 3, y - 2)
    poly(d, "#a5d380", 48, 78, 58, 70, 66, 74, 73, 70, 73, 93, 48, 91, o=None)
    line(d, "#e8c890", 50, 90, 58, 84, 54, 78, 62, 74, 58, 66, w=3)
    tree(d, 68, 86, 5)
    house(d, 66, 72, 8, 6)
    pencil(d, 57, 67, 16, "#e8475f")


@scene("64870")  # 8초 인류: 휴대폰 어항 속을 맴도는 금붕어
def _(d):
    bands(d, 16, Y1, ("#6e430f", "#8a5a1f", "#a8742c"))
    d.rounded_rectangle((25, 42, 63, 97), 5, fill="#1b2440", outline=INK)
    d.rectangle((28, 47, 60, 90), fill="#8fd3ea")
    d.rectangle((28, 47, 60, 52), fill="#c6ebf5")
    d.rectangle((28, 85, 60, 90), fill="#f2cfa4")
    line(d, "#ffffff", 40, 94, 48, 94, w=2)
    poly(d, "#ff9f4a", 38, 68, 30, 61, 32, 69, 30, 77)
    oval(d, 45, 69, 9, 6, "#ff9f4a")
    poly(d, "#e8734f", 41, 63, 48, 63, 44, 58)
    disc(d, 49, 68, 2, "#ffffff", INK)
    for x, y in ((56, 63), (54, 57), (57, 53)):
        disc(d, x, y, 1, "#ffffff")
    line(d, "#4e8a4a", 33, 88, 32, 82, 34, 78, w=2)
    disc(d, 64, 47, 8, "#e8475f", INK)
    disc(d, 64, 45, 2, None, "#ffffff")
    disc(d, 64, 49, 2, None, "#ffffff")
