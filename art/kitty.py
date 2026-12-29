"""고양이 두 마리. 까미(샴)는 모자를 쓴 사서이고, 애기(터키시앙고라)는 곁에 얌전히 있는 조수다."""

import draw as D
import draw2 as D2
from PIL import Image, ImageChops, ImageDraw

H, O = D.H, D.O
KKAMI = {"fur": "#f3e3c6", "stripe": "#ddc49c", "mask": "#7a5243", "ear": "#b98a7a", "line": "#fff4dc", "tag": "ㄲ"}
AEGI = {"fur": "#ffffff", "stripe": "#e3e7f2", "mask": None, "ear": "#f4a3a8", "line": O, "tag": "ㅇ"}
FRAME, BLUE = "#f6c453", "#4aa8f0"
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


def coat(cat, body=False):
    """털옷만 입힌 고양이. 눈과 입은 따로 그린다."""
    im = D2.cat(cat["fur"], cat["stripe"], body, white=cat["mask"] or cat["fur"])
    px = im.load()

    def both(x, y, c):
        px[x, y] = px[23 - x, y] = H(c)

    for y, row in enumerate(D2.HEAD):
        for x, c in enumerate(row):
            if c == "a":
                both(x, y, cat["ear"])
            # 샴의 진한 얼굴과 귀
            elif cat["mask"] and c in "fsch" and ((c == "f" and y < 5 and x < 7) or (7 <= y <= 13 and x >= 7) or (5 <= y <= 12 and x >= 4 and x + y > 13)):
                both(x, y, cat["mask"])
    if not cat["mask"]:  # 앙고라의 긴 볼털
        for x, y in ((2, 6), (1, 9), (3, 12), (2, 13)):
            both(x, y, "#cfd6e6")
    if body:
        for y, row in enumerate(D2.BODY):
            for x, c in enumerate(row):
                if c in "fw":
                    both(x, y + 16, cat["mask"] if cat["mask"] and y >= 5 else cat["fur"])
        d = ImageDraw.Draw(im)  # 이름 첫 글자를 새긴 목걸이
        d.rectangle((8, 17, 15, 21), fill=H(FRAME), outline=H("#a8682a"))
        if cat["tag"] == "ㄲ":
            for x in (9, 12):
                d.line((x, 18, x + 2, 18, x + 2, 20), fill=H(O))
        else:
            d.rectangle((10, 18, 13, 20), outline=H(O))
    return im


def eye(d, x, y, kind, side, cat=KKAMI, frame=True):
    """눈 하나. 안쪽은 4x4칸이고, 까미는 그 둘레에 안경테가 있다."""
    shut = kind in ("line", "arch", "sleep", "squeeze")
    a, b = x + 1, y + 1
    if frame:
        d.rectangle((x, y, x + 5, y + 5), outline=H(FRAME))
    d.rectangle((a, b, a + 3, b + 3), fill=H((cat["mask"] or cat["fur"]) if shut else BLUE))
    dot = lambda *p: d.point([(a + u, b + v) for u, v in p], fill=H(cat["line"]))  # noqa: E731
    if kind == "line":
        dot((0, 2), (1, 2), (2, 2), (3, 2))
    elif kind == "arch":
        dot((0, 2), (1, 1), (2, 1), (3, 2))
    elif kind == "sleep":
        dot((0, 1), (1, 2), (2, 2), (3, 1))
    elif kind == "squeeze":
        dot(*(((0, 0), (1, 1), (2, 2), (1, 3)) if side < 0 else ((3, 0), (2, 1), (1, 2), (2, 3))))
    elif kind == "big":
        d.rectangle((a, b, a + 3, b + 3), fill=H(O))
        d.rectangle((a, b, a + 1, b + 1), fill=H("#ffffff"))
        d.point([(a + 1, b + 3), (a + 2, b + 3), (a + 3, b + 3), (a + 3, b + 2)], fill=H(BLUE))
    elif kind == "dot":
        d.rectangle((a, b, a + 3, b + 3), fill=H("#ffffff"))
        d.rectangle((a + 1, b + 1, a + 2, b + 2), fill=H(O))
    else:
        u, v = {"open": (1, 1), "left": (0, 1), "right": (2, 1), "down": (1, 2), "half": (1, 2)}[kind]
        d.rectangle((a + u, b + v, a + u + 1, b + 3), fill=H(O))
        d.point((a + u, b + v), fill=H("#ffffff"))
        if kind == "half":
            d.rectangle((a, b, a + 3, b + 1), fill=H(cat["mask"] or cat["fur"]))
            d.line((a, b + 1, a + 3, b + 1), fill=H(cat["line"]))
    if not frame and not shut and kind != "half":
        d.line((a, b - 1, a + 3, b - 1), fill=H(O))


def mouth(d, x, y, kind, skin=KKAMI["mask"]):
    """(x, y)는 코 아래 가운데 두 칸 중 왼쪽."""
    if kind in ("smile", "yawn", "round", "lick", "wave"):
        d.rectangle((x, y, x + 1, y), fill=H(skin))
    d.rectangle((x, y - 1, x + 1, y - 1), fill=H("#e0899a"))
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
    """까미의 머리와 모자."""
    eyes, lips, low, hat, _ = POSES[pose]
    dx += {"left": -1, "right": 1}.get(pose, 0)  # 사람을 좋아해 보는 쪽으로 고개를 내민다
    x, y = 17 + dx, 17 + dy + low
    im.alpha_composite(coat(KKAMI), (x, y))
    d = ImageDraw.Draw(im)
    eye(d, x + 3, y + 6, eyes, -1)
    eye(d, x + 15, y + 6, eyes, 1)
    d.line((x + 9, y + 8, x + 14, y + 8), fill=H(FRAME))
    mouth(d, x + 11, y + 12, lips)
    if lips in ("smile", "lick"):
        for a in (3, 18):
            d.line((x + a, y + 12, x + a + 2, y + 12), fill=H("#f08a8a"))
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
            ear = coat(KKAMI).crop((a, 0, a + 7, 5))
            im.alpha_composite(ear, (x + a, y - 4 + (a > 0 and pose == "rub")))


def paws(im, dx, dy, pose):
    """솥 가장자리에 걸친 앞발. 솥을 그린 뒤에 부른다."""
    kind, d = POSES[pose][4], ImageDraw.Draw(im)
    if kind == "rim":
        for x in (13, 40):
            d.rounded_rectangle((x + dx, 28 + dy, x + 5 + dx, 33 + dy), 2, fill=H(KKAMI["mask"]), outline=H(O))
    elif kind == "up":
        d.rounded_rectangle((29 + dx, 30 + dy, 34 + dx, 37 + dy), 2, fill=H(KKAMI["mask"]), outline=H(O))


TAIL = [
    ((47, 37), (50, 30), (50, 24), (52, 20)),
    ((47, 37), (50, 30), (51, 25), (51, 20)),
    ((47, 37), (49, 30), (49, 25), (47, 20)),
    ((47, 37), (50, 30), (51, 25), (51, 20)),
]


def tail(im, dx, dy, step):
    pts = [(x + dx, y + dy) for x, y in TAIL[step]]
    d = ImageDraw.Draw(im)
    for w, c in ((5, O), (3, KKAMI["mask"])):
        d.line(pts, fill=H(c), width=w, joint="curve")
        x, y = pts[-1]
        d.ellipse((x - w // 2, y - w // 2, x + w // 2, y + w // 2), fill=H(c))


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


# 애기: 눈, 입, 머리 높이. static/cat.js의 CALM과 순서가 같다
CALM = {
    "idle": ("open", "shut", 0),
    "blink": ("line", "shut", 0),
    "look": ("big", "shut", -1),
    "sleep": ("sleep", "shut", 1),
    "breathe": ("sleep", "shut", 2),
    "happy": ("arch", "shut", 0),
    "purr": ("arch", "shut", 1),
    "bite": ("half", "bite", -1),
    "lick": ("sleep", "lick", 0),
}
CALM_BOX = (34, 46)


def plume(d, pts):
    """앙고라의 북슬북슬한 꼬리."""
    for grow, c in ((1, O), (0, AEGI["fur"])):
        for i, (x, y) in enumerate(pts):
            r = 2 + (i in (2, 3)) + grow
            d.ellipse((x - r, y - r, x + r, y + r), fill=H(c))
        d.line(pts, fill=H(c), width=5 + grow * 2)


def aegi(im, x, y, pose, body=False, step=0, side=False):
    """머리 왼쪽 위가 (x, y)인 애기. body면 앉아 있고, 아니면 앞발을 모으고 엎드린다."""
    eyes, lips, low = CALM[pose]
    d = ImageDraw.Draw(im)
    way = (0, 1, 0, -1)[step]
    if side:  # 옆으로 엎드려 머리 뒤로 몸통이 보인다
        rise = pose == "breathe"
        d.rounded_rectangle((x + 10, y + 5 + rise, x + 31, y + 18), 6, fill=H(AEGI["fur"]), outline=H(O))
        d.line((x + 25, y + 7 + rise, x + 28, y + 9 + rise), fill=H("#cfd6e6"))
        d.arc((x + 21, y + 10, x + 30, y + 20), 180, 290, fill=H("#cfd6e6"))  # 뒷다리
        d.rounded_rectangle((x + 20 - way, y + 15, x + 31, y + 18), 2, fill=H(AEGI["fur"]), outline=H(O))  # 앞으로 감은 꼬리
    elif body:
        plume(d, [(x + 2, y + 21), (x - 2, y + 18), (x - 3 - way, y + 13), (x - 2 - way, y + 8)])
    else:
        plume(d, [(x + 3, y + 15), (x - 2, y + 14), (x - 4, y + 11 - way), (x - 2, y + 7 - way)])
    if body:
        im.alpha_composite(coat(AEGI, True).crop((0, 14, 24, 24)), (x, y + 14))
    im.alpha_composite(coat(AEGI), (x, y + low))
    d = ImageDraw.Draw(im)
    top = y + low
    for a, turn in ((3, -1), (15, 1)):
        eye(d, x + a, top + 6, eyes, turn, AEGI, False)
    mouth(d, x + 11, top + 12, "shut" if lips == "bite" else lips, AEGI["fur"])
    if lips == "bite":  # 기분이 좋으면 살짝 문다
        d.rectangle((x + 9, top + 12, x + 14, top + 14), fill=H("#8b2f4c"), outline=H(O))
        d.point([(x + 10, top + 13), (x + 13, top + 13)], fill=H("#ffffff"))
    if eyes == "arch":
        for a in (3, 18):
            d.line((x + a, top + 12, x + a + 2, top + 12), fill=H("#f4a3a8"))
    if not body:
        for a in (5, 13):
            d.rounded_rectangle((x + a, y + 14, x + a + 5, y + 18), 2, fill=H(AEGI["fur"]), outline=H(O))


def calm_strip(body=False, side=False):
    """배경이 비치는 애기의 표정 띠. 칸마다 꼬리 위치도 조금씩 다르다."""
    w, h = CALM_BOX
    out = Image.new("RGBA", (w * len(CALM), h))
    for i, pose in enumerate(CALM):
        cell = Image.new("RGBA", (w, h))
        aegi(cell, 1 if side else 8, 2, pose, body, {"look": 1, "happy": 1, "purr": 3, "breathe": 0}.get(pose, 0), side)
        out.paste(cell, (w * i, 0))
    return out


def peek():
    """처방전 맨 아래까지 쫓아온 까미."""
    out = Image.new("RGBA", (96, 34))
    for i, pose in enumerate(("listen", "happy")):
        cell = Image.new("RGBA", (48, 34))
        head(cell, -5, 1, pose)
        paws(cell, -5, 1, pose)
        out.paste(cell, (48 * i, 0))
    return out
