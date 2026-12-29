"""솥 뒤의 고양이 사서. 약장과 조제 화면이 같은 고양이를 쓰고, 표정만 갈아 끼운다."""

import draw as D
import draw2 as D2
from PIL import Image, ImageChops, ImageDraw

H, O = D.H, D.O
FUR, STRIPE, WHITE, FRAME = "#f3a54a", "#c9722a", "#fff8ec", "#4a3190"
BOX = (8, 0, 56, 42)  # 약장 그림에서 고양이가 움직이는 자리

# 이름: 눈, 입, 머리 높이, 모자 높이, 앞발. static/cat.js의 POSES와 순서가 같다
POSES = {
    "idle": ("open", "shut", 0, 0, ""),
    "blink": ("line", "shut", 0, 0, ""),
    "left": ("left", "shut", 0, 0, ""),
    "right": ("right", "shut", 0, 0, ""),
    "down": ("down", "shut", 0, 0, ""),
    "listen": ("big", "shut", 0, 0, "rim"),
    "nod": ("line", "shut", 2, 2, "rim"),
    "happy": ("arch", "smile", -1, -1, "rim"),
    "rub": ("arch", "smile", 0, 1, "rim"),
    "sleep": ("sleep", "shut", 2, 2, "rim"),
    "snore": ("sleep", "drool", 3, 3, "rim"),
    "wow": ("dot", "round", -1, -4, "rim"),
    "yawn": ("squeeze", "yawn", 0, 0, ""),
    "sulk": ("half", "wave", 1, 1, ""),
    "lick": ("sleep", "lick", 1, 1, "up"),
}


def eye(d, x, y, kind, side):
    """안경알 하나. 안쪽은 4x4칸이다."""
    shut = kind in ("line", "arch", "sleep", "squeeze", "half")
    d.rectangle((x, y, x + 5, y + 5), fill=H(FUR if shut else "#ffffff"), outline=H(FRAME))
    a, b = x + 1, y + 1
    dot = lambda *p: d.point([(a + u, b + v) for u, v in p], fill=H(O))  # noqa: E731
    if kind in ("open", "left", "right", "down", "big"):
        u, v = {"open": (1, 1), "left": (0, 1), "right": (2, 1), "down": (1, 2), "big": (1, 0)}[kind]
        d.rectangle((a + u, b + v, a + u + 1, b + 3), fill=H(O))
        d.point((a + u, b + v), fill=H("#a9c4ff"))
        if kind == "big":
            d.rectangle((a, b + 1, a + 3, b + 2), fill=H(O))
            d.point([(a, b), (a + 3, b + 3)], fill=H("#ffffff"))
            d.point([(a + 1, b), (a + 1, b + 1)], fill=H("#a9c4ff"))
    elif kind == "dot":
        d.rectangle((a + 1, b + 1, a + 2, b + 2), fill=H(O))
    elif kind == "line":
        dot((0, 2), (1, 2), (2, 2), (3, 2))
    elif kind == "arch":
        dot((0, 2), (1, 1), (2, 1), (3, 2))
    elif kind == "sleep":
        dot((0, 1), (1, 2), (2, 2), (3, 1))
    elif kind == "squeeze":
        dot(*(((0, 0), (1, 1), (2, 2), (1, 3)) if side < 0 else ((3, 0), (2, 1), (1, 2), (2, 3))))
    elif kind == "half":
        d.rectangle((a, b + 2, a + 3, b + 3), fill=H("#ffffff"))
        d.line((a, b + 1, a + 3, b + 1), fill=H(O))
        d.rectangle((a + 1, b + 2, a + 2, b + 3), fill=H(O))


def mouth(d, x, y, kind):
    """(x, y)는 코 아래 가운데 두 칸 중 왼쪽."""
    if kind in ("smile", "yawn", "round", "lick", "wave"):
        d.rectangle((x, y, x + 1, y), fill=H(WHITE))
    if kind == "smile":
        d.line((x - 2, y, x + 3, y), fill=H(O))
        d.rectangle((x - 1, y + 1, x + 2, y + 1), fill=H("#e0697c"))
        d.point([(x - 2, y - 1), (x + 3, y - 1)], fill=H(O))
    elif kind == "yawn":
        d.rectangle((x - 1, y, x + 2, y + 2), fill=H("#8b2f4c"), outline=H(O))
        d.point([(x, y + 2), (x + 1, y + 2)], fill=H("#f4a3a8"))
    elif kind == "round":
        d.rectangle((x, y + 1, x + 1, y + 2), fill=H(O))
    elif kind == "wave":
        d.point([(x - 2, y + 1), (x - 1, y), (x, y + 1), (x + 1, y), (x + 2, y + 1), (x + 3, y)], fill=H(O))
    elif kind == "lick":
        d.rectangle((x, y, x + 1, y + 1), fill=H("#e0697c"))
    elif kind == "drool":
        d.ellipse((x + 3, y - 1, x + 7, y + 3), fill=H("#d8f6fa"), outline=H("#46a5bb"))
        d.point((x + 4, y), fill=H("#ffffff"))


def head(im, dx, dy, pose):
    eyes, lips, low, hat, _ = POSES[pose]
    x, y = 17 + dx, 17 + dy + low
    im.alpha_composite(D2.cat(FUR, STRIPE, False), (x, y))
    d = ImageDraw.Draw(im)
    eye(d, x + 3, y + 6, eyes, -1)
    eye(d, x + 15, y + 6, eyes, 1)
    d.line((x + 9, y + 8, x + 14, y + 8), fill=H(FRAME))
    mouth(d, x + 11, y + 12, lips)
    if lips in ("smile", "lick"):
        for a in (3, 18):
            d.line((x + a, y + 12, x + a + 2, y + 12), fill=H("#f08a8a"))
    d.rectangle((x + 5, y + 16, x + 18, y + 17), fill=H(FRAME))
    at = lambda *p: [(a + dx, b + dy + hat) for a, b in p]  # noqa: E731
    cloth = H("#5a3aa8")
    d.polygon(at((18, 19), (40, 19), (37, 16), (21, 16)), fill=cloth, outline=H(O))
    if eyes == "sleep" and lips != "lick":  # 졸 때는 모자 끝이 옆으로 처진다
        d.polygon(at((22, 16), (36, 16), (35, 11), (39, 13), (42, 12), (40, 8), (34, 5), (27, 7)), fill=cloth, outline=H(O))
    else:
        d.polygon(at((22, 16), (36, 16), (32, 7), (36, 3), (30, 3), (26, 8)), fill=cloth, outline=H(O))
    d.line(at((23, 15), (35, 15)), fill=H("#f6c453"))
    d.line(at((23, 14), (34, 14)), fill=H("#f6c453"))
    d.line(at((27, 9), (25, 13)), fill=H("#8d6cda"))
    if pose in ("listen", "happy", "rub"):  # 귀를 챙 밖으로 쫑긋 세운다
        for a in (0, 17):
            ear = D2.cat(FUR, STRIPE, False).crop((a, 0, a + 7, 5))
            im.alpha_composite(ear, (x + a, y - 4 + (a > 0 and pose == "rub")))


def paws(im, dx, dy, pose):
    """솥 가장자리에 걸친 앞발. 솥을 그린 뒤에 부른다."""
    kind, d = POSES[pose][4], ImageDraw.Draw(im)
    if kind == "rim":
        for x in (13, 40):
            d.rounded_rectangle((x + dx, 28 + dy, x + 5 + dx, 33 + dy), 2, fill=H(WHITE), outline=H(O))
            d.point([(x + 2 + dx, 32 + dy), (x + 3 + dx, 32 + dy)], fill=H(O))
    elif kind == "up":
        d.rounded_rectangle((29 + dx, 30 + dy, 34 + dx, 37 + dy), 2, fill=H(WHITE), outline=H(O))
        d.rectangle((30 + dx, 35 + dy, 33 + dx, 37 + dy), fill=H(FUR))


TAIL = [
    ((47, 37), (50, 30), (50, 24), (52, 20)),
    ((47, 37), (50, 30), (51, 25), (51, 20)),
    ((47, 37), (49, 30), (49, 25), (47, 20)),
    ((47, 37), (50, 30), (51, 25), (51, 20)),
]


def tail(im, dx, dy, step):
    pts = [(x + dx, y + dy) for x, y in TAIL[step]]
    d = ImageDraw.Draw(im)
    for w, c in ((5, O), (3, FUR)):
        d.line(pts, fill=H(c), width=w, joint="curve")
        x, y = pts[-1]
        d.ellipse((x - w // 2, y - w // 2, x + w // 2, y + w // 2), fill=H(c))
    x, y = pts[-1]
    d.rectangle((x - 1, y - 1, x + 1, y + 1), fill=H(WHITE))
    x, y = pts[2]
    d.line((x - 1, y + 2, x + 1, y + 2), fill=H(STRIPE))


def strips(scene, dx, dy):
    """scene(pose, step)을 불러 표정 띠와 꼬리 띠를 만든다."""
    box = (BOX[0] + dx, BOX[1] + dy, BOX[2] + dx, BOX[3] + dy)
    w, h = box[2] - box[0], box[3] - box[1]
    faces, tails = Image.new("RGBA", (w * len(POSES), h)), Image.new("RGBA", (w * len(TAIL), h))
    for i, pose in enumerate(POSES):
        faces.paste(scene(pose, None).crop(box), (w * i, 0))
    plain = scene("idle", None).crop(box)
    for i in range(len(TAIL)):
        with_tail = scene("idle", i).crop(box)
        changed = ImageChops.difference(with_tail.convert("RGB"), plain.convert("RGB")).convert("L").point(lambda v: 255 if v else 0)
        tails.paste(with_tail, (w * i, 0), changed)
    return faces, tails
