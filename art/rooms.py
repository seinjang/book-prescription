"""처방전 위쪽의 방. 처방마다 방이 다르고 고양이 사서가 그 방에서 하던 일을 한다. 네 장을 옆으로 이어 움직인다."""

import math
import random

import kitty
import potion as P
from PIL import Image, ImageDraw

H, O = P.H, P.O
W, HT, FLOOR, FRAMES = 130, 80, 62, 4


class Pen:
    def __init__(self, im):
        self.im, self.d = im, ImageDraw.Draw(im)

    def rect(self, x0, y0, x1, y1, c, o=None):
        self.d.rectangle((x0, y0, x1, y1), fill=H(c), outline=H(o) if o else None)

    def line(self, c, *p, w=1):
        self.d.line(p, fill=H(c), width=w)

    def poly(self, c, *p, o=None):
        self.d.polygon(p, fill=H(c), outline=H(o) if o else None)

    def oval(self, x, y, rx, ry, c, o=None):
        self.d.ellipse((x - rx, y - ry, x + rx, y + ry), fill=H(c), outline=H(o) if o else None)

    def dot(self, c, *p):
        self.d.point(p, fill=H(c))

    def glow(self, x, y, r, c, a):
        P.glow(self.im, x, y, r, c, a)
        self.d = ImageDraw.Draw(self.im)

    def cat(self, x, y, pose):
        """머리 왼쪽 위가 (x, y)인 온몸 까미."""
        self.im.alpha_composite(kitty.coat(kitty.KKAMI, True), (x, y))
        kitty.head(self.im, x - 17, y - 17, pose)
        self.d = ImageDraw.Draw(self.im)

    def aegi(self, x, y, pose, step, body=False):
        kitty.aegi(self.im, x, y, pose, body, step)
        self.d = ImageDraw.Draw(self.im)


def planks(p, y, base, dark, light):
    p.rect(0, y, W, HT, base)
    p.line(O, 0, y, W, y)
    p.line(light, 0, y + 1, W, y + 1)
    for i, yy in enumerate((y + 6, y + 12)):
        p.line(dark, 0, yy, W, yy)
        for x in range(12 + i * 17, W, 34):
            p.line(dark, x, yy - 5, x, yy)


def bricks(p, y1, a, b, w=18, h=8):
    for y in range(0, y1, h):
        for x in range(-(y // h % 2) * w // 2, W, w):
            p.rect(x, y, x + w - 1, y + h - 1, a, b)


def warmth(p, f):
    """벽난로 방. 불 앞에서 둘이 나란히 존다."""
    p.rect(0, 0, W, FLOOR, "#6b2540")
    for x in range(4, W, 10):
        p.line("#7a2c49", x, 0, x, FLOOR)
        for y in range(5 + x % 4 * 3, FLOOR, 14):
            p.dot("#8b3a56", (x + 4, y), (x + 5, y + 1), (x + 3, y + 1), (x + 4, y + 2))
    planks(p, FLOOR, "#4b2736", "#3a1c2a", "#6b3a48")
    p.glow(98, 56, 46, "#ff9a4a", 70)
    p.rect(84, 24, 128, FLOOR, "#9a5a52", O)
    for y in range(28, FLOOR, 5):
        for x in range(85 + y % 2 * 4, 127, 8):
            p.line("#7f4640", x, y, x + 5, y)
    p.rect(81, 20, 129, 24, "#c48a5e", O)
    p.line("#e0a878", 82, 21, 128, 21)
    p.rect(90, 38, 108, FLOOR, "#2a1524", O)
    for x, w, c in ((99, 7, "#e8573f"), (99, 5, "#ff8a3c"), (99, 3, "#ffd35c")):
        h = w * 2 + (f + w) % 3
        p.poly(c, (x - w, 60), (x - w // 2, 60 - h * 2 // 3), (x + (f % 2), 60 - h), (x + w // 2, 60 - h // 2), (x + w, 60))
    p.line("#8a5240", 92, 60, 106, 60, w=3)
    P.candle(p.im, 101, 19, 6)
    p.d = ImageDraw.Draw(p.im)
    for x, c in ((114, "#46a5bb"), (118, "#f6c453"), (122, "#8d6cda")):
        p.rect(x, 11 + x % 3, x + 3, 19, c, O)
    p.oval(112, 73, 18, 5, "#d95f78", O)
    p.oval(112, 73, 13, 3, "#f49aa8")
    p.cat(102, 48 + (f in (1, 2)), "sleep" if f % 2 else "snore")
    p.aegi(80, 57, "breathe" if f in (1, 2) else "sleep", 0)
    for i in range(2):
        t = (f + i * 2) % 4
        x, y = 124 + i, 42 - t * 4
        p.line("#ffffff", x, y, x + 2, y, x, y + 2, x + 2, y + 2)


def wisdom(p, f):
    """별을 보는 탑."""
    bricks(p, FLOOR, "#33285e", "#291f4e")
    planks(p, FLOOR, "#2b2150", "#211843", "#5a469c")
    p.d.pieslice((44, -21, 126, 61), 180, 360, fill=H("#8d6cda"), outline=H(O))
    p.rect(44, 20, 126, 56, "#8d6cda", O)
    p.d.pieslice((48, -17, 122, 57), 180, 360, fill=H("#141c3c"))
    p.rect(48, 20, 122, 54, "#141c3c")
    r = random.Random(4)
    for i in range(34):
        x, y = r.randint(58, 120), r.randint(2, 52)
        if (x - 89) ** 2 + (min(y, 20) - 20) ** 2 < 900 and (i + f) % 4:
            p.dot("#ffffff" if i % 3 else "#ffe7a8", (x, y))
            if i % 6 == 0:
                p.dot("#c0a8f8", (x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))
    p.oval(109, 13, 6, 6, "#ffe7a8")
    p.oval(112, 11, 5, 5, "#141c3c")
    if f == 2:
        p.line("#ffffff", 70, 6, 80, 10)
        p.dot("#ffe7a8", (81, 10), (82, 11))
    p.rect(49, 55, 129, 58, "#c0a8f8", O)
    p.line("#1b1238", 93, 60, 88, 74, w=2)
    p.line("#1b1238", 95, 60, 100, 74, w=2)
    p.line("#1b1238", 94, 58, 94, 72, w=2)
    p.poly("#dfa03d", (80, 41), (84, 37), (104, 53), (100, 58), o=O)
    p.poly("#f6c453", (77, 38), (82, 33), (87, 37), (82, 42), o=O)
    p.line("#ffe7a8", 85, 40, 100, 52)
    p.cat(103, 46, ("left", "left", "blink", "listen")[f])
    p.aegi(18, 57, ("idle", "blink", "look", "idle")[f], f)


def adventure(p, f):
    """밤바다를 가는 배."""
    for y in range(FLOOR):
        p.line(("#143a52", "#17465f", "#1c5570", "#236883", "#2f8098")[min(y * 5 // FLOOR, 4)], 0, y, W, y)
    r = random.Random(9)
    for i in range(18):
        x, y = r.randint(52, 128), r.randint(2, 26)
        if (i + f) % 4:
            p.dot("#ffffff", (x, y))
    p.oval(116, 11, 6, 6, "#fff0c0")
    for x, y, w in ((60 + f, 34, 20), (94 - f, 28, 18)):
        p.d.rounded_rectangle((x, y, x + w, y + 4), 2, fill=H("#4f93a8"))
        p.d.rounded_rectangle((x + 4, y - 3, x + w - 5, y + 2), 2, fill=H("#4f93a8"))
    p.rect(0, 44, W, FLOOR, "#1a5a78")
    p.line("#96e4ee", 0, 44, W, 44)
    for i in range(16):
        x, y = (i * 31 + f * 3) % W, 47 + i * 5 % 13
        p.line("#5fbccf" if i % 2 else "#0f4460", x, y, x + 5, y)
    p.poly("#2a6a5c", (52, 44), (58, 39), (66, 41), (72, 37), (80, 44))
    planks(p, FLOOR, "#8a5240", "#6b3f32", "#c48a5e")
    p.line(O, 0, 52, W, 52, w=4)
    p.line("#c48a5e", 0, 52, W, 52, w=2)
    for x in range(3, W, 13):
        p.rect(x, 54, x + 2, FLOOR, "#a8694a", O)
    x, y = 91, 56
    for k in range(4):
        a = k * math.pi / 4 + f * math.pi / 16
        u, v = 13 * math.cos(a), 13 * math.sin(a)
        p.line(O, x - u, y - v, x + u, y + v, w=3)
        p.line("#d9986a", x - u, y - v, x + u, y + v)
    p.d.ellipse((x - 9, y - 9, x + 9, y + 9), outline=H(O), width=4)
    p.d.ellipse((x - 8, y - 8, x + 8, y + 8), outline=H("#a8694a"), width=2)
    p.oval(x, y, 2, 2, "#f6c453", O)
    p.rect(89, 70, 93, 78, "#8a5240", O)
    p.cat(103, 45 + (f in (1, 2)), ("left", "left", "happy", "left")[f])
    p.rect(98, 62, 106, 66, kitty.KKAMI["mask"], O)
    p.aegi(18, 57 + (f in (1, 2)), ("idle", "happy", "purr", "happy")[f], f)


def courage(p, f):
    """대장간. 달군 검을 두드린다."""
    bricks(p, FLOOR, "#4d3118", "#3d2612")
    planks(p, FLOOR, "#3a2413", "#2b1a0d", "#6e4a24")
    p.glow(76, 54, 40, "#ff9a3c", 60)
    for i, (x, c) in enumerate(((95, "#c2cad8"), (106, "#9aa9b8"), (117, "#c2cad8"))):
        p.line("#8a5240", x, 6, x, 10, w=2)
        if i == 1:
            p.oval(x, 17, 5, 6, "#d95f78", O)
            p.line("#fff4dc", x, 13, x, 21)
            p.line("#fff4dc", x - 3, 16, x + 3, 16)
        else:
            p.poly(c, (x - 1, 26), (x - 1, 14), (x, 11), (x + 1, 14), (x + 1, 26), o=O)
            p.line("#f6c453", x - 3, 25, x + 3, 25, w=2)
    p.line("#8a5240", 90, 6, 122, 6, w=2)
    p.poly("#5b6a7c", (80, 58), (104, 58), (100, 63), (97, 64), (98, 72), (102, 75), (84, 75), (88, 72), (89, 64), (84, 63), o=O)
    p.line("#9aa9b8", 82, 59, 102, 59)
    p.line(O, 76, 56, 98, 56, w=4)
    p.line("#ff8a3c", 78, 56, 97, 56, w=2)
    p.line("#ffe48a", 81, 56, 91, 56)
    p.cat(104, 46 + (f == 2), ("listen", "listen", "nod", "happy")[f])
    x, y = ((104, 40), (101, 38), (90, 52), (98, 46))[f]
    p.line(O, 107, 65, x, y, w=4)
    p.line("#d9986a", 107, 65, x, y, w=2)
    p.rect(x - 5, y - 3, x + 3, y + 2, "#c2cad8", O)
    p.oval(107, 65, 3, 3, kitty.KKAMI["mask"], O)
    p.aegi(18, 57, ("idle", "idle", "blink", "look")[f], f)
    if f == 2:
        for u, v in ((-9, -6), (-6, -11), (0, -12), (6, -9), (-13, -2), (9, -4), (-3, -8), (4, -14)):
            p.rect(88 + u, 54 + v, 89 + u, 55 + v, "#ffe48a")
    if f == 3:
        for u, v in ((-14, -9), (-8, -16), (2, -18), (11, -12)):
            p.dot("#ffb84a", (88 + u, 54 + v))


def study(p, f):
    """내 서재. 까미는 안락의자에서 책을 읽고 애기는 책 더미 위에서 존다."""
    p.rect(0, 0, W, FLOOR, "#23405a")
    for x in range(6, W, 12):
        p.line("#294a66", x, 0, x, FLOOR)
    planks(p, FLOOR, "#4b2f3a", "#3a232d", "#6b4552")
    p.glow(112, 24, 34, "#ffb84d", 60)
    p.rect(66, 6, 92, 36, "#c48a5e", O)
    p.rect(68, 8, 90, 34, "#1a2450")
    r = random.Random(3)
    for i in range(12):
        if (i + f) % 4:
            p.dot("#ffffff", (r.randint(69, 89), r.randint(9, 32)))
        else:
            r.random(), r.random()
    p.oval(83, 14, 4, 4, "#ffe7a8")
    p.line("#c48a5e", 79, 8, 79, 34)
    p.line("#c48a5e", 68, 21, 90, 21)
    p.line(O, 121, 20, 121, 66, w=3)
    p.line("#c48a5e", 121, 20, 121, 66)
    p.poly("#f6c453", (115, 8), (127, 8), (129, 20), (111, 20), o=O)
    p.rect(114, 66, 128, 68, "#8a5240", O)
    p.d.rounded_rectangle((78, 34, 114, 70), 6, fill=H("#8b2f4c"), outline=H(O))
    p.d.rounded_rectangle((82, 38, 110, 60), 4, fill=H("#a84060"))
    p.cat(84, 42 + (f == 2), ("down", "down", "nod", "blink")[f])
    for x in (74, 108):
        p.d.rounded_rectangle((x, 54, x + 10, 74), 3, fill=H("#8b2f4c"), outline=H(O))
    p.poly("#46a5bb", (85, 58), (96, 62), (107, 58), (107, 68), (96, 72), (85, 68), o=O)
    p.poly("#fff4dc", (87, 57), (96, 60), (105, 57), (105, 60), (96, 63), (87, 60))
    p.rect(85, 74, 107, 76, "#5d2036", O)
    for i, c in enumerate(("#8d6cda", "#f6c453", "#46a57c")):
        p.rect(40 + i % 2, 74 - i * 4, 68 - i % 2, 78 - i * 4, c, O)
    p.aegi(42, 47, "breathe" if f in (1, 2) else "sleep", 0)


def present(opened):
    """선물 상자. 물약병과 크기가 같아 여는 장면을 함께 쓴다."""
    im = Image.new("RGBA", (44, 48))
    p = Pen(im)
    p.rect(6, 22, 38, 46, "#d95f78", O)
    p.rect(7, 23, 12, 45, "#f49aa8")
    p.rect(19, 23, 25, 45, "#f6c453")
    if opened:
        p.rect(8, 23, 36, 25, "#5c1f37")
        p.poly("#e8788e", (28, 6), (43, 12), (40, 19), (25, 13), o=O)
        return im
    p.rect(3, 15, 41, 22, "#e8788e", O)
    p.rect(19, 16, 25, 21, "#f6c453")
    for s in (-1, 1):
        p.oval(22 + s * 7, 10, 6, 4, "#f6c453", O)
        p.oval(22 + s * 7, 10, 2, 1, "#a8682a")
    p.rect(19, 8, 25, 14, "#ffe48a", O)
    return im


ROOMS = {"study": study, "warmth": warmth, "wisdom": wisdom, "adventure": adventure, "courage": courage}


def strip(key):
    out = Image.new("RGBA", (W * FRAMES, HT))
    for f in range(FRAMES):
        im = Image.new("RGBA", (W, HT), H(O))
        ROOMS[key](Pen(im), f)
        out.paste(im, (W * f, 0))
    return out


def tile(key):
    """방 아래로 이어지는 바닥 무늬."""
    base, dark = {"warmth": ("#4b2736", "#3f1f2d"), "wisdom": ("#2b2150", "#241a45"), "adventure": ("#17465f", "#123b52"), "courage": ("#3a2413", "#2f1c0e")}[key]
    im = Image.new("RGBA", (34, 24), H(base))
    p = Pen(im)
    if key == "adventure":  # 물결
        for x, y in ((2, 4), (19, 10), (8, 17), (26, 21)):
            p.line(dark, x, y, x + 3, y - 1, x + 6, y)
    else:
        for i in range(4):
            p.line(dark, 0, i * 6 + 5, 34, i * 6 + 5)
            p.line(dark, 8 + i % 2 * 17, i * 6, 8 + i % 2 * 17, i * 6 + 5)
    return im


def blank(group, flag):
    """아직 장면을 그리지 않은 책의 표지. 처방 문장만 새기고, 제목은 화면에서 글자로 얹는다."""
    im = Image.new("RGBA", (86, 106))
    p = Pen(im)
    p.rect(3, 3, 85, 103, group.dark, O)
    p.rect(8, 4, 83, 100, "#fff4dc")
    p.line("#d9b98a", 82, 5, 82, 99)
    p.line("#d9b98a", 5, 100, 82, 100)
    p.rect(0, 0, 80, 99, group.dark, O)
    p.rect(0, 0, 7, 99, group.base, O)
    p.line(group.light, 1, 1, 1, 98)
    p.rect(12, 5, 76, 94, group.dark, group.light)
    for x in (12, 74):
        for y in (5, 92):
            p.rect(x, y, x + 2, y + 2, "#f6c453")
    for y in (8, 12, 88, 92):
        p.line("#f6c453", 1, y, 6, y)
    mark = flag.crop((6, 9, 26, 29)).resize((40, 40), 0)
    ring = Image.new("L", mark.size)
    ImageDraw.Draw(ring).ellipse((1, 1, 38, 38), fill=255)
    im.paste(mark, (24, 49), ring)
    p.d.ellipse((24, 49, 63, 88), outline=H("#f6c453"))
    p.poly("#d95f78" if group.name != "온기" else "#46a5bb", (60, 100), (64, 100), (64, 105), (62, 103), (60, 105))
    return im


def desk():
    """고민 쓰는 화면 아래의 책상 소품."""
    im = Image.new("RGBA", (130, 34))
    p = Pen(im)
    P.candle(im, 8, 32, 14)
    p = Pen(im)
    p.rect(26, 22, 38, 32, "#46a5bb", O)
    p.rect(29, 18, 35, 22, "#1c5d75", O)
    p.line("#96e4ee", 28, 24, 28, 30)
    p.line(O, 33, 18, 44, 2, w=5)
    p.line("#fff4dc", 33, 18, 44, 2, w=3)
    p.line("#d9b98a", 33, 19, 44, 3)
    for i, (c, w) in enumerate((("#d95f78", 13), ("#f6c453", 11), ("#8d6cda", 12))):
        p.rect(62 - w, 28 - i * 5, 62 + w, 32 - i * 5, c, O)
        p.line("#fff4dc", 62 + w - 5, 30 - i * 5, 62 + w - 1, 30 - i * 5)
    return im


def library():
    """PC 화면 양옆에 까는 어두운 서가."""
    im = Image.new("RGBA", (160, 180), H("#120e26"))
    p = Pen(im)
    r = random.Random(12)
    colors = ("#4a2438", "#33265e", "#1c4456", "#54391c", "#2c4a34", "#4a3f5c")
    for k in range(4):
        y = k * 45 + 40
        x = 6
        while x < 150:
            if r.random() < 0.14:
                x += r.randint(6, 12)
                continue
            w, h, c = r.randint(3, 6), r.randint(20, 31), r.choice(colors)
            p.rect(x, y - h, min(x + w, 153), y, c, "#0b0818")
            p.line("#8a7440", x + 1, y - h + 4, min(x + w, 153) - 1, y - h + 4)
            x += w + 1
        p.rect(0, y, 160, y + 4, "#3a2430", "#0b0818")
        p.line("#54364a", 0, y + 1, 160, y + 1)
    p.rect(154, 0, 160, 180, "#3a2430", "#0b0818")
    for x, y in ((52, 85), (112, 175)):
        p.rect(x - 9, y - 32, x + 9, y - 1, "#120e26")
        P.glow(im, x, y - 14, 18, "#ffb84d", 40)
        P.candle(im, x - 2, y - 1, 8)
        p.d = ImageDraw.Draw(im)
    p.rect(96, 98, 122, 129, "#120e26")
    p.oval(109, 125, 10, 5, "#3d3658", "#0b0818")
    p.oval(101, 122, 5, 4, "#3d3658", "#0b0818")
    p.poly("#3d3658", (97, 120), (98, 115), (101, 118))
    p.poly("#3d3658", (102, 118), (105, 115), (105, 120))
    p.line("#c0a8f8", 99, 122, 100, 122)
    p.line("#c0a8f8", 102, 122, 103, 122)
    return im
