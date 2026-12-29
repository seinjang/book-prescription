"""처방전에 넣는 도트 책 표지. 실제 표지를 보고 그리지 않고, 책의 내용을 장면으로 새로 그린다."""

import math
import random
import re

from PIL import Image, ImageDraw, ImageFont

W, H = 86, 106
X0, Y0, X1, Y1 = 9, 3, 79, 98  # 그림이 들어가는 자리
INK = "#17203a"


def disc(d, x, y, r, fill, outline=None):
    d.ellipse((x - r, y - r, x + r, y + r), fill=fill, outline=outline)


def bands(d, y0, y1, colors):
    step = (y1 - y0) / len(colors)
    for i, c in enumerate(colors):
        d.rectangle((X0, round(y0 + i * step), X1, y1), fill=c)


def stars(d, seed, count, y0, y1, colors=("#ffffff", "#ffe7a8")):
    r = random.Random(seed)
    for i in range(count):
        x, y = r.randint(X0 + 2, X1 - 2), r.randint(y0, y1)
        d.point((x, y), fill=r.choice(colors))
        if i % 5 == 0:
            d.point([(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)], fill="#c0a8f8")


def cloud(d, x, y, w, light, shade):
    d.ellipse((x, y + 3, x + w // 2, y + 10), fill=light)
    d.ellipse((x + w // 4, y, x + w * 3 // 4, y + 9), fill=light)
    d.ellipse((x + w // 2, y + 3, x + w, y + 10), fill=light)
    d.rectangle((x + 3, y + 7, x + w - 3, y + 10), fill=light)
    d.line((x + 3, y + 11, x + w - 4, y + 11), fill=shade)


def person(d, x, y, coat, hair="#5c3431"):
    """발끝이 (x, y)인 작은 사람."""
    d.rectangle((x - 2, y - 7, x + 2, y - 2), fill=coat, outline=INK)
    d.line((x - 1, y - 1, x - 1, y), fill=INK)
    d.line((x + 1, y - 1, x + 1, y), fill=INK)
    d.rectangle((x - 2, y - 12, x + 2, y - 8), fill="#ffd9b0", outline=INK)
    d.line((x - 2, y - 13, x + 2, y - 13), fill=hair)
    d.line((x - 2, y - 12, x + 2, y - 12), fill=hair)


def sunday_sigh(d):  # 회사 책상 위로 반은 맑고 반은 비
    m = 41
    d.rectangle((X0, Y0, m, Y1), fill="#ffd98a")
    d.rectangle((m, Y0, X1, Y1), fill="#5d6f9e")
    disc(d, 25, 53, 7, "#ff9f4a", "#d9772a")
    for a in range(8):
        x, y = math.cos(a * math.pi / 4), math.sin(a * math.pi / 4)
        d.line((25 + 9 * x, 53 + 9 * y, 25 + 12 * x, 53 + 12 * y), fill="#ff9f4a")
    cloud(d, 46, 44, 24, "#dfe6f5", "#9aa9cf")
    for x, y in ((49, 58), (55, 61), (61, 57), (67, 61), (52, 66), (64, 66)):
        d.line((x, y, x - 1, y + 3), fill="#96d9e4")
    d.rectangle((X0, 86, X1, Y1), fill="#8a5240")
    d.line((X0, 86, X1, 86), fill="#d9986a")
    d.line((X0, 92, X1, 92), fill="#6b4338")
    d.rectangle((28, 66, 54, 82), fill="#e8ecf5", outline=INK)  # 모니터
    d.rectangle((30, 68, 52, 79), fill="#2b3a66")
    for y, w in ((70, 14), (73, 18), (76, 9)):
        d.line((32, y, 32 + w, y), fill="#96d9e4")
    d.rectangle((38, 83, 44, 85), fill="#9aa9cf", outline=INK)
    d.rectangle((58, 78, 65, 85), fill="#d95f78", outline=INK)  # 머그잔
    d.arc((63, 79, 69, 84), 270, 90, fill=INK)
    d.line((60, 73, 61, 76), fill="#ffffff")
    d.line((63, 72, 62, 75), fill="#ffffff")
    d.rectangle((13, 79, 24, 85), fill="#fff4dc", outline=INK)  # 서류 더미
    for y in (81, 83):
        d.line((14, y, 23, y), fill="#d9b98a")


def quit_urge(d):  # 4시를 가리키는 해시계 아래로 떠나는 돛단배
    bands(d, Y0, 84, ("#ffb45c", "#ffc56e", "#ffd68a", "#ffe6ac"))
    disc(d, 36, 69, 14, "#fff4dc", "#c9722a")
    disc(d, 36, 69, 12, "#fffaf0", "#f0c070")
    for a in range(12):
        x, y = math.sin(a * math.pi / 6), -math.cos(a * math.pi / 6)
        d.point((round(36 + 10 * x), round(69 + 10 * y)), fill="#8a4d12")
    d.line((36, 69, 36, 61), fill=INK)
    d.line((36, 69, 41, 72), fill="#d95f78", width=2)
    disc(d, 36, 69, 1, INK)
    d.rectangle((X0, 84, X1, Y1), fill="#2f8fa8")
    d.line((X0, 84, X1, 84), fill="#96e4ee")
    r = random.Random(3)
    for _ in range(20):
        x, y = r.randint(X0, X1 - 6), r.randint(86, Y1)
        d.line((x, y, x + r.randint(2, 5), y), fill=r.choice(("#96e4ee", "#1c5d75", "#ffe6ac")))
    d.line((62, 69, 62, 88), fill=INK)
    d.polygon([(63, 69), (63, 86), (74, 86)], fill="#ffffff", outline=INK)
    d.polygon([(61, 73), (61, 86), (53, 86)], fill="#d95f78", outline=INK)
    d.polygon([(51, 88), (76, 88), (71, 94), (56, 94)], fill="#a8694a", outline=INK)
    d.line((53, 89, 73, 89), fill="#d9986a")
    for x, y in ((16, 58), (56, 57), (68, 61)):  # 갈매기
        d.line((x - 3, y - 1, x, y + 1), fill=INK)
        d.line((x, y + 1, x + 3, y - 1), fill=INK)
    d.rectangle((14, 86, 25, 94), fill="#6b4338", outline=INK)  # 물에 띄워 보낸 서류 가방
    d.arc((16, 83, 23, 89), 180, 360, fill=INK)
    d.line((15, 90, 24, 90), fill="#f6c453")


def feed_overdose(d):  # 구름 위로 끝없이 이어지는 계단
    bands(d, Y0, Y1, ("#3a2a72", "#4a3a8a", "#5f4ba6", "#7a66c2", "#9a86d8"))
    stars(d, 11, 26, 5, 60)
    disc(d, 38, 43, 7, "#ffe7a8")
    disc(d, 41, 41, 6, "#4a3a8a")
    for i in range(11):
        x, y = 14 + i * 6, 88 - i * 5
        d.rectangle((x, y, x + 7, Y1), fill="#2d2160")
        d.rectangle((x, y, x + 7, y + 2), fill="#c0a8f8")
        d.line((x, y, x + 7, y), fill="#e9dcff")
        d.line((x, y, x, y + 5), fill=INK)
    for i, coat in enumerate(("#46a5bb", "#dfa03d", "#d95f78")):
        person(d, 24 + i * 18, 82 - i * 15, coat)
    d.line((22, 70, 27, 67), fill="#ffd9b0")  # 위를 올려다보며 뻗은 팔
    cloud(d, 8, 88, 30, "#efe6ff", "#c0a8f8")
    cloud(d, 34, 91, 26, "#dccbff", "#a48ce0")
    cloud(d, 56, 87, 26, "#efe6ff", "#c0a8f8")
    cloud(d, 10, 56, 18, "#8d78cf", "#6b57b0")


def cannot_refuse(d):  # 어두운 방에서 빛이 쏟아지는 문을 여는 사람
    d.rectangle((X0, Y0, X1, Y1), fill="#33255f")
    for y in range(44, 86, 7):
        for x in range(X0 - (y // 7 % 2) * 6, X1, 13):
            d.rectangle((max(x, X0), y, min(x + 12, X1), y + 6), outline="#2a1e50")
    d.rectangle((X0, 86, X1, Y1), fill="#221843")
    d.polygon([(33, 86), (56, 86), (66, Y1), (20, Y1)], fill="#e0b56a")
    d.polygon([(36, 86), (53, 86), (59, Y1), (28, Y1)], fill="#ffe0a0")
    d.rectangle((31, 44, 57, 86), fill="#6b4338", outline=INK)
    d.rectangle((34, 47, 54, 86), fill="#fff0c0")
    d.rectangle((38, 51, 54, 86), fill="#fffbe8")
    d.polygon([(54, 47), (66, 51), (66, 91), (54, 86)], fill="#a8694a", outline=INK)  # 열린 문짝
    d.polygon([(57, 53), (63, 55), (63, 66), (57, 65)], outline="#6b4338")
    d.polygon([(57, 70), (63, 71), (63, 84), (57, 82)], outline="#6b4338")
    disc(d, 57, 68, 1, "#f6c453")
    d.polygon([(42, 78), (48, 78), (52, 91), (38, 91)], fill="#d95f78", outline=INK)  # 망토
    d.line((45, 80, 45, 90), fill="#8b2f4c")
    d.rectangle((42, 71, 48, 77), fill="#ffd9b0", outline=INK)
    d.rectangle((42, 70, 48, 73), fill="#5c3431", outline=INK)
    d.rectangle((40, 84, 42, 86), fill="#ffd9b0")
    d.line((14, 60, 14, 72), fill="#f6c453")  # 벽에 걸린 열쇠
    disc(d, 14, 58, 3, "#33255f", "#f6c453")
    d.line((14, 69, 17, 69), fill="#f6c453")
    d.line((14, 72, 17, 72), fill="#f6c453")
    for x, y in ((40, 56), (50, 60), (46, 53)):
        d.point((x, y), fill="#f6c453")


def phone_attached(d):  # 휴대폰 낚싯바늘에 걸려 새어 나가는 전구
    bands(d, Y0, Y1, ("#164a60", "#1c5d75", "#23708a", "#2c86a0"))
    for x, y, s in ((13, 44, 1), (66, 52, 2), (17, 64, 2), (69, 72, 1), (12, 82, 1), (62, 90, 1)):
        disc(d, x, y, s, None, "#96e4ee")
    for r, c in ((21, "#2f7f90"), (17, "#5fa58c")):
        disc(d, 33, 67, r, c)
    disc(d, 33, 65, 13, "#ffe48a", INK)
    disc(d, 31, 62, 9, "#fff3c0")
    d.polygon([(25, 74), (41, 74), (38, 82), (28, 82)], fill="#ffe48a")
    d.line((24, 74, 28, 82), fill=INK)
    d.line((42, 74, 38, 82), fill=INK)
    d.line((29, 80, 29, 70), fill="#d9772a")
    d.line((37, 80, 37, 70), fill="#d9772a")
    d.line((29, 70, 31, 73, 33, 70, 35, 73, 37, 70), fill="#d9772a")
    d.rectangle((27, 82, 39, 91), fill="#9aa9b8", outline=INK)
    for y in (84, 87, 90):
        d.line((28, y, 38, y), fill="#5b6a7c")
    d.rectangle((31, 92, 35, 94), fill=INK)
    d.rectangle((54, 45, 68, 68), fill="#1b2440", outline=INK)  # 휴대폰
    d.rectangle((56, 48, 66, 64), fill="#96e4ee")
    d.rectangle((57, 50, 65, 53), fill="#ffffff")
    d.rectangle((57, 55, 65, 58), fill="#ffffff")
    d.rectangle((57, 60, 62, 62), fill="#ffffff")
    disc(d, 68, 45, 3, "#e8475f", INK)
    d.line((61, 68, 61, 78), fill="#ffffff")  # 낚싯줄과 바늘
    d.arc((53, 73, 61, 83), 0, 180, fill="#ffffff")
    d.line((53, 78, 53, 75), fill="#ffffff")
    d.line((53, 75, 55, 77), fill="#ffffff")
    for x, y in ((47, 74), (50, 80), (46, 86), (52, 88)):
        d.rectangle((x, y, x + 1, y + 1), fill="#ffe48a")


def blanket_kick(d):  # 구름 바다를 떠가는 침대
    bands(d, Y0, Y1, ("#4a2a5c", "#6a3a70", "#944c80", "#c06a8c", "#e89a9c"))
    stars(d, 21, 24, 5, 62)
    disc(d, 58, 51, 9, "#fff0c0", "#f6c453")
    disc(d, 62, 48, 8, "#944c80")
    d.line((60, 40, 60, 40), fill="#ffffff")
    d.rectangle((19, 66, 22, 88), fill="#8a5240", outline=INK)  # 침대
    d.rectangle((58, 72, 61, 88), fill="#8a5240", outline=INK)
    d.rectangle((22, 78, 58, 85), fill="#a8694a", outline=INK)
    d.rectangle((22, 73, 58, 79), fill="#fff4dc", outline=INK)
    d.rounded_rectangle((23, 68, 33, 74), 2, fill="#ffffff", outline=INK)
    d.ellipse((27, 63, 35, 71), fill="#ffd9b0", outline=INK)
    d.pieslice((26, 61, 36, 71), 180, 330, fill="#5c3431", outline=INK)
    d.line((31, 67, 33, 67), fill=INK)
    d.polygon([(35, 73), (39, 68), (53, 69), (59, 74), (59, 81), (35, 81)], fill="#6f8fd8", outline=INK)
    for x, y in ((41, 72), (47, 75), (53, 73), (43, 78), (54, 78)):
        d.rectangle((x, y, x + 1, y + 1), fill="#ffe7a8")
    for x, y, s in ((38, 60, 1), (43, 55, 2), (47, 47, 3)):  # 꿈 방울
        disc(d, x, y, s, "#ffffff", "#c0a8f8")
    cloud(d, 8, 86, 28, "#ffe3e0", "#f0b0b4")
    cloud(d, 30, 89, 28, "#fff2ee", "#f6c4c4")
    cloud(d, 50, 85, 28, "#ffe3e0", "#f0b0b4")
    cloud(d, 9, 54, 16, "#b0688e", "#8a4a78")


def from_tomorrow(d):  # 한 계단마다 조금씩 자라는 싹
    bands(d, Y0, Y1, ("#fff0b8", "#ffe59a", "#ffd97c", "#ffcb60"))
    disc(d, 61, 52, 7, "#ff9f4a")
    disc(d, 61, 52, 5, "#ffc06a")
    for i, y in enumerate((88, 82, 76, 70)):
        x = X0 + 1 + i * 16
        d.rectangle((x, y, X1, Y1), fill=("#a8694a", "#94573d")[i % 2])
        d.line((x, y, X1, y), fill="#6fbf5f")
        d.line((x, y + 1, X1, y + 1), fill="#4e8a4a")
        d.line((x, y, x, Y1), fill=INK)
        for k in range(3):
            d.point((x + 4 + k * 4, y + 6 + k * 3 % 5), fill="#d9986a")
    leaf, dark = "#6fbf5f", "#4e8a4a"
    d.ellipse((16, 84, 19, 87), fill="#6b4338", outline=INK)  # 씨앗
    d.line((33, 81, 33, 77), fill=dark)  # 새싹
    d.ellipse((29, 75, 33, 78), fill=leaf, outline=dark)
    d.ellipse((33, 74, 37, 77), fill=leaf, outline=dark)
    d.line((50, 75, 50, 64), fill=dark)  # 줄기
    for x, y in ((45, 70), (50, 67), (45, 64), (50, 61)):
        d.ellipse((x, y, x + 5, y + 3), fill=leaf, outline=dark)
    d.rectangle((64, 58, 67, 69), fill="#8a5240", outline=INK)  # 나무
    for x, y, r in ((60, 55, 6), (70, 55, 5), (65, 49, 7)):
        disc(d, min(x, X1 - r), y, r, leaf, dark)
    for x, y in ((62, 47), (66, 52), (59, 55), (69, 57)):
        d.point((x, y), fill="#c4f0a8")
    for x, y in ((63, 54), (68, 50)):
        disc(d, x, y, 1, "#d95f78")
    d.polygon([(15, 74), (21, 74), (23, 81), (13, 81)], fill="#46a5bb", outline=INK)  # 물뿌리개
    d.line((23, 77, 27, 73), fill=INK)
    d.arc((11, 72, 17, 80), 90, 270, fill=INK)
    for x, y in ((28, 75), (30, 73), (30, 78)):
        d.point((x, y), fill="#2f8fa8")


def same_day(d):  # 우주에서 바다, 땅속 화석까지 잘라 본 세상
    d.rectangle((X0, Y0, X1, 60), fill="#141c3c")
    stars(d, 31, 30, 5, 58)
    disc(d, 57, 50, 6, "#e39a5a", "#8a4d12")
    d.line((53, 48, 60, 48), fill="#ffd08a")
    d.arc((46, 46, 68, 54), 330, 215, fill="#ffe7a8")
    disc(d, 20, 48, 3, "#96d9e4")
    d.line((28, 55, 35, 50), fill="#ffffff")
    d.point([(36, 49), (37, 49), (36, 48)], fill="#ffe7a8")
    d.rectangle((X0, 60, X1, 76), fill="#2f8fa8")
    d.line((X0, 60, X1, 60), fill="#d8f6fa")
    for x in range(X0, X1, 8):
        d.line((x, 61, x + 3, 61), fill="#96e4ee")
    d.ellipse((38, 64, 58, 73), fill="#1c5d75", outline=INK)  # 고래
    d.polygon([(57, 68), (64, 63), (64, 72)], fill="#1c5d75", outline=INK)
    d.line((41, 71, 52, 72), fill="#96d9e4")
    d.point((42, 67), fill="#ffffff")
    d.polygon([(16, 68), (22, 66), (22, 70)], fill="#f6c453")
    d.point((24, 68), fill="#f6c453")
    for y, c in ((76, "#e0b878"), (83, "#b9794f"), (90, "#8a5240")):
        d.rectangle((X0, y, X1, Y1), fill=c)
        d.line((X0, y, X1, y), fill="#f3dfb4" if y == 76 else "#6b4338")
    disc(d, 22, 86, 6, "#f3dfb4", INK)  # 암모나이트
    d.arc((18, 82, 26, 90), 20, 330, fill="#8a5240")
    d.arc((20, 84, 25, 89), 60, 360, fill="#8a5240")
    d.line((38, 87, 60, 87), fill="#fff4dc")  # 공룡 뼈
    for x in range(41, 58, 3):
        d.line((x, 84, x, 91), fill="#fff4dc")
    d.rectangle((60, 83, 68, 88), fill="#fff4dc", outline=INK)
    d.point((65, 85), fill=INK)
    d.line((62, 88, 67, 88), fill=INK)
    d.line((34, 90, 38, 87), fill="#fff4dc")


def two_am(d):  # 새벽 두 시, 불 켜진 창가의 삼각김밥과 라면
    d.rectangle((X0, Y0, X1, Y1), fill="#5a2a42")
    d.rectangle((13, 42, 69, 80), fill="#1e2850", outline=INK)  # 창밖
    d.rectangle((14, 60, 28, 79), fill="#2f3c6e")
    d.rectangle((29, 54, 41, 79), fill="#27325f")
    d.rectangle((42, 63, 68, 79), fill="#2f3c6e")
    for x, y in ((17, 64), (22, 69), (32, 58), (37, 66), (46, 67), (54, 71), (63, 67)):
        d.rectangle((x, y, x + 1, y + 2), fill="#ffd35c")
    disc(d, 58, 50, 4, "#ffe7a8")
    disc(d, 60, 49, 3, "#1e2850")
    for x, y in ((18, 47), (27, 50), (36, 46), (47, 48), (45, 56), (65, 58)):
        d.point((x, y), fill="#ffffff")
    d.line((41, 42, 41, 80), fill="#c48a5e")
    d.rectangle((12, 41, 70, 43), fill="#c48a5e", outline=INK)
    d.rectangle((X0, 80, X1, Y1), fill="#c9785a")
    d.line((X0, 80, X1, 80), fill="#f3b48a")
    d.line((X0, 95, X1, 95), fill="#8a4a3c")
    d.polygon([(23, 73), (33, 90), (13, 90)], fill="#ffffff", outline=INK)  # 삼각김밥
    d.rectangle((18, 83, 28, 90), fill="#20302c", outline=INK)
    d.point([(22, 79), (25, 81), (21, 81)], fill="#d9d9e8")
    d.polygon([(41, 77), (61, 77), (58, 92), (44, 92)], fill="#fff4dc", outline=INK)  # 컵라면
    d.polygon([(42, 81), (60, 81), (59, 87), (43, 87)], fill="#d95f78")
    disc(d, 51, 84, 2, "#ffe7a8")
    d.rectangle((40, 75, 62, 78), fill="#ffffff", outline=INK)
    d.line((54, 74, 68, 66), fill="#e0b060")
    d.line((56, 75, 70, 69), fill="#a8694a")
    for x in (45, 50):
        d.line((x, 72, x + 1, 69, x, 66), fill="#ffffff")


def family_talk(d):  # 가지 위에서 마주 보고 이야기하는 새 두 마리
    bands(d, Y0, Y1, ("#ffe9b0", "#ffe0a0", "#ffd690", "#f8c878"))
    disc(d, 41, 66, 24, "#fff3cc")
    for x0, y0, x1, y1, c, tail in ((13, 41, 36, 54, "#ffffff", 26), (43, 46, 69, 59, "#96d9e4", 54)):
        d.rounded_rectangle((x0, y0, x1, y1), 3, fill=c, outline=INK)
        d.polygon([(tail, y1), (tail + 5, y1), (tail + 1, y1 + 4)], fill=c, outline=INK)
        d.line((tail + 1, y1, tail + 4, y1), fill=c)
    d.polygon([(20, 46), (22, 44), (24, 46), (26, 44), (28, 46), (24, 51)], fill="#d95f78")
    for x in (50, 55, 60):
        d.rectangle((x, 52, x + 2, 54), fill=INK)
    d.line((X0, 91, 30, 87, 55, 89, X1, 84), fill=INK, width=5)  # 가지
    d.line((X0, 91, 30, 87, 55, 89, X1, 84), fill="#8a5240", width=3)
    for x, y in ((14, 86), (38, 91), (62, 90), (70, 80)):
        d.ellipse((x - 3, y - 2, x + 3, y + 2), fill="#6fbf5f", outline="#4e8a4a")
    for x, side, body, wing in ((27, 1, "#d95f78", "#8b2f4c"), (54, -1, "#46a5bb", "#1c5d75")):
        d.polygon([(x - side * 6, 78), (x - side * 14, 84), (x - side * 6, 83)], fill=wing, outline=INK)
        d.ellipse((x - 8, 69, x + 8, 86), fill=body, outline=INK)
        d.ellipse((x + side * 3 - 5, 76, x + side * 3 + 5, 85), fill="#fff4dc")
        d.ellipse((x - side * 4 - 4, 74, x - side * 4 + 4, 83), fill=wing)
        d.rectangle(sorted_box(x + side * 3, 73, x + side * 4, 74), fill=INK)
        d.polygon([(x + side * 7, 74), (x + side * 11, 76), (x + side * 7, 78)], fill="#f6c453", outline=INK)
        d.line((x - 2, 86, x - 2, 88), fill="#c9722a")
        d.line((x + 2, 86, x + 2, 88), fill="#c9722a")
    for x, y in ((17, 63), (66, 67), (40, 62)):
        disc(d, x, y, 1, "#d95f78")


def sorted_box(x0, y0, x1, y1):
    return min(x0, x1), y0, max(x0, x1), y1


# 장면과 제목. 순서는 증상 목록과 같다.
COVERS = {
    "sunday-sigh": (sunday_sigh, "일의 기쁨과\n슬픔"),
    "quit-urge": (quit_urge, "나는\n4시간만\n일한다"),
    "feed-overdose": (feed_overdose, "불안"),
    "cannot-refuse": (cannot_refuse, "미움받을\n용기"),
    "phone-attached": (phone_attached, "도둑맞은\n집중력"),
    "blanket-kick": (blanket_kick, "달러구트\n꿈 백화점"),
    "from-tomorrow": (from_tomorrow, "아주 작은\n반복의 힘"),
    "same-day": (same_day, "거의 모든\n것의 역사"),
    "two-am": (two_am, "불편한\n편의점"),
    "family-talk": (family_talk, "비폭력대화"),
}


def potion_scene(bottle, group, seed):
    """직접 그린 장면이 없는 책에 쓰는 표지. 책마다 하늘과 별 자리가 다르다."""

    def draw(d):
        skies = {
            "온기": (("#5c2140", "#8b2f4c", "#b84a63"), ("#3a1f3d", "#6e2a4b", "#d98a6a")),
            "지혜": (("#241a4d", "#4a3190", "#6d52b8"), ("#1d2348", "#3a3f86", "#8d6cda")),
            "모험": (("#123a4d", "#1c5d75", "#3f8fa3"), ("#173052", "#2b6b8f", "#7cc0b8")),
            "용기": (("#4d2c0b", "#7d4f16", "#c07f2c"), ("#3d2440", "#8a4d32", "#e0a24a")),
        }[group.name]
        bands(d, 16, 88, skies[seed % 2])
        stars(d, seed, 26, 20, 80)
        moon = 18 + seed % 50
        disc(d, moon, 52, 4, "#ffe7a8")
        disc(d, moon + 2, 50, 4, skies[seed % 2][1])
        d.rectangle((X0, 90, X1, Y1), fill="#8a5240")
        d.line((X0, 90, X1, 90), fill="#d9986a")
        d.line((X0, 95, X1, 95), fill="#6b4338")
        d._image.alpha_composite(bottle, ((X0 + X1) // 2 - 21, 45))

    return draw


def wrap(title, font_path):
    """긴 제목을 제목 띠에 들어갈 세 줄까지 나눈다."""
    font, limit = ImageFont.truetype(font_path, 12), X1 - X0 - 3
    title = re.split(r"[:(=]", re.sub(r"^\([^)]*\)\s*", "", title))[0].strip()
    lines = [""]
    for word in title.split():
        if lines[-1] and font.getlength(f"{lines[-1]} {word}") <= limit:
            lines[-1] += f" {word}"
            continue
        if lines[-1]:
            lines.append("")
        for letter in word:
            if font.getlength(lines[-1] + letter) > limit:
                lines.append("")
            lines[-1] += letter
    if len(lines) > 3:
        lines = lines[:3]
        while font.getlength(lines[2] + "...") > limit:
            lines[2] = lines[2][:-1]
        lines[2] += "..."
    return "\n".join(lines)


def cover(scene, title, group, font_path):
    im = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    # 뒤표지와 종이
    d.rectangle((3, 3, W - 1, H - 3), fill=group.dark, outline=INK)
    d.rectangle((W - 5, 4, W - 3, H - 6), fill="#fff4dc")
    d.rectangle((4, H - 7, W - 3, H - 5), fill="#fff4dc")
    d.line((W - 4, 5, W - 4, H - 7), fill="#d9b98a")
    d.line((5, H - 6, W - 4, H - 6), fill="#d9b98a")
    # 그림
    d.rectangle((0, 0, X1 + 1, Y1 + 1), fill=INK)
    scene(d)
    d.rectangle((X1 + 1, 0, W, H - 8), fill=(0, 0, 0, 0))
    d.rectangle((X1 + 2, 3, W - 1, H - 3), fill=group.dark, outline=INK)
    d.rectangle((X1 + 2, 4, W - 3, H - 6), fill="#fff4dc")
    d.line((X1 + 4, 5, X1 + 4, H - 7), fill="#d9b98a")
    d.rectangle((4, Y1 + 2, W - 3, H - 5), fill="#fff4dc")
    d.line((5, H - 6, W - 4, H - 6), fill="#d9b98a")
    d.line((3, Y1 + 2, 3, H - 3), fill=INK)
    # 제목 띠
    lines = title.split("\n")
    bottom = 8 + 13 * len(lines)
    d.rectangle((X0, Y0, X1, bottom + 3), fill=group.dark)
    d.rectangle((X0 + 1, Y0 + 1, X1 - 1, bottom + 1), outline=group.light)
    d.line((X0, bottom + 4, X1, bottom + 4), fill=INK)
    for x in (X0 + 1, X1 - 1):
        for y in (Y0 + 1, bottom + 1):
            d.point((x, y), fill="#f6c453")
    font = ImageFont.truetype(font_path, 12)
    for i, line in enumerate(lines):
        width = d.textlength(line, font=font)
        assert width <= X1 - X0 - 3, line
        d.text((round((X0 + X1 - width) / 2) + 1, 6 + i * 13), line, font=font, fill="#fff4dc")
    # 책등
    d.rectangle((0, 0, 7, Y1 + 1), fill=group.base, outline=INK)
    d.line((1, 1, 1, Y1), fill=group.light)
    d.line((6, 1, 6, Y1), fill=group.dark)
    for y in (8, 12, Y1 - 10, Y1 - 6):
        d.line((1, y, 6, y), fill="#f6c453")
    d.line((8, 1, 8, Y1), fill=INK)
    d.line((8, 1, X1, 1), fill=group.light)
    d.line((8, 2, X1, 2), fill=group.base)
    d.line((0, 0, X1 + 1, 0), fill=INK)
    d.line((X1 + 1, 0, X1 + 1, Y1 + 1), fill=INK)
    d.line((0, Y1 + 1, X1 + 1, Y1 + 1), fill=INK)
    # 책갈피 끈
    d.polygon([(60, Y1 + 2), (64, Y1 + 2), (64, H - 1), (62, H - 3), (60, H - 1)], fill="#d95f78" if group.name != "온기" else "#46a5bb")
    return im
