"""책 표지 장면에 쓰는 도트 소품. 따로 말이 없으면 (x, y)는 소품 바닥의 가운데다."""

import math

from covers import INK, X0, X1, Y0, Y1, bands, disc

SKY = {
    "day": ("#8fd3ea", "#a9def0", "#c6ebf5", "#e2f6fa"),
    "dusk": ("#5c3a78", "#a34f7e", "#e07f74", "#ffb870"),
    "night": ("#141c3c", "#1d2850", "#2a3868", "#3a4a80"),
    "dawn": ("#f7b7a3", "#ffcba4", "#ffdfb0", "#fff0c8"),
    "gold": ("#ffcb60", "#ffd97c", "#ffe59a", "#fff0b8"),
    "mint": ("#9fd8c4", "#b8e4d2", "#d2efe0", "#e8f8ee"),
    "rose": ("#e89a9c", "#f2b3b0", "#f9ccc4", "#ffe3da"),
    "violet": ("#4a3a8a", "#6a55ae", "#8f7ccc", "#b8a8e4"),
    "teal": ("#164a60", "#1c5d75", "#23708a", "#2c86a0"),
    "grey": ("#6f7c98", "#8a96b0", "#a5b0c6", "#c2cad8"),
    "wine": ("#3a1f3d", "#54284a", "#742f50", "#944058"),
}


def sky(d, name, y=Y1):
    bands(d, 16, y, SKY[name])


def rect(d, x0, y0, x1, y1, c, o=INK):
    d.rectangle((x0, y0, x1, y1), fill=c, outline=o)


def oval(d, x, y, rx, ry, c, o=INK):
    d.ellipse((x - rx, y - ry, x + rx, y + ry), fill=c, outline=o)


def poly(d, c, *p, o=INK):
    d.polygon(list(zip(p[::2], p[1::2])), fill=c, outline=o)


def line(d, c, *p, w=1):
    d.line(p, fill=c, width=w)


def dots(d, c, *p):
    d.point(p, fill=c)


def ground(d, y, c, top=None):
    d.rectangle((X0, y, X1, Y1), fill=c)
    if top:
        line(d, top, X0, y, X1, y)


def room(d, wall, floor, y=84, stripe=None):
    d.rectangle((X0, Y0, X1, y), fill=wall)
    if stripe:
        for x in range(X0 + 3, X1, 8):
            line(d, stripe, x, Y0, x, y)
    ground(d, y, floor, INK)


def table(d, y=84, c="#a8694a", top="#d9986a", low="#8a5240"):
    ground(d, y, c, INK)
    d.rectangle((X0, y + 1, X1, y + 2), fill=top)
    line(d, low, X0, y + 8, X1, y + 8)


def sea(d, y, c="#2f8fa8", light="#96e4ee"):
    ground(d, y, c, light)
    for i in range(14):
        x, yy = X0 + (i * 29) % 64, y + 3 + (i * 7) % max(Y1 - y - 3, 1)
        line(d, light if i % 3 else "#1c5d75", x, yy, x + 3 + i % 3, yy)


def hill(d, x, y, rx, ry, c):
    d.ellipse((x - rx, y - ry, x + rx, y + ry), fill=c)


def mountain(d, x, y, w, h, c="#6f7fb0", snow="#ffffff", shade="#56659a"):
    poly(d, c, x - w, y, x, y - h, x + w, y)
    poly(d, shade, x, y - h, x + w, y, x + w // 4, y, o=None)
    k = h // 3
    if snow:
        r = w * k // h
        poly(d, snow, x, y - h, x - r, y - h + k, x - r // 3, y - h + k - 2, x, y - h + k + 2, x + r // 2, y - h + k - 2, x + r, y - h + k, o=None)
    line(d, INK, x - w, y, x, y - h, x + w, y)


def tree(d, x, y, r=8, c="#6fbf5f", dark="#4e8a4a", h=None):
    h = h or r + 3
    rect(d, x - 1, y - h, x + 1, y, "#8a5240")
    for dx, dy, k in ((-r // 2, -h, r * 2 // 3), (r // 2, -h, r * 2 // 3), (0, -h - r // 2, r * 3 // 4)):
        disc(d, x + dx, y + dy, k, c, dark)
    d.ellipse((x - r // 2, y - h - r // 2, x + r // 2, y - h + r // 3), fill=c)
    dots(d, "#d2f2b8", (x - 2, y - h - r // 2), (x + 2, y - h - 1), (x - r // 2, y - h))


def pine(d, x, y, h=24, c="#2f7a5c", dark="#1f5745"):
    rect(d, x - 1, y - 4, x + 1, y, "#8a5240")
    for i in range(3):
        w, t = h // 3 - i * 2, y - 3 - i * h // 4
        poly(d, c, x - w, t, x, t - h // 3 - 2, x + w, t, o=dark)


def bush(d, x, y, c="#6fbf5f", dark="#4e8a4a"):
    for dx, r in ((-4, 4), (4, 4), (0, 5)):
        d.pieslice((x + dx - r, y - r, x + dx + r, y + r), 180, 360, fill=c, outline=dark)


def flower(d, x, y, c="#d95f78", h=8):
    line(d, "#4e8a4a", x, y, x, y - h)
    dots(d, "#6fbf5f", (x + 1, y - 3), (x + 2, y - 4), (x - 1, y - 2))
    d.rectangle((x - 1, y - h - 2, x + 1, y - h), fill=c)
    dots(d, c, (x - 2, y - h - 1), (x + 2, y - h - 1), (x, y - h - 3), (x, y - h + 1))
    dots(d, "#ffe7a8", (x, y - h - 1))


def pot(d, x, y, c="#d9774a", leaf="#6fbf5f"):
    line(d, "#4e8a4a", x, y - 8, x, y - 14)
    for dx, dy in ((-5, -14), (5, -15), (-3, -19), (3, -20)):
        d.ellipse((x + dx - 3, y + dy - 2, x + dx + 3, y + dy + 2), fill=leaf, outline="#4e8a4a")
    poly(d, c, x - 5, y - 8, x + 5, y - 8, x + 3, y, x - 3, y)


def grass(d, y, c="#4e8a4a", n=14):
    for i in range(n):
        x = X0 + 2 + (i * 37) % 67
        dots(d, c, (x, y - i % 3), (x + 1, y - i % 3 - 1), (x + 2, y - i % 3))


def house(d, x, y, w=20, h=14, wall="#fff4dc", roof="#d95f78", lit="#ffd35c", door="#8a5240"):
    a, b = x - w // 2, x + w // 2
    rect(d, b - 6, y - h - 10, b - 3, y - h - 2, wall)
    rect(d, a, y - h, b, y, wall)
    poly(d, roof, a - 3, y - h, x, y - h - w // 2, b + 3, y - h)
    rect(d, a + 3, y - 8, a + 7, y, door)
    rect(d, b - 8, y - 9, b - 3, y - 4, lit)


def block(d, x, y, w, h, c, lit="#ffd35c", seed=1):
    rect(d, x, y - h, x + w, y, c)
    for j, yy in enumerate(range(y - h + 3, y - 3, 5)):
        for i, xx in enumerate(range(x + 3, x + w - 2, 4)):
            d.rectangle((xx, yy, xx + 1, yy + 2), fill=lit if (i * 5 + j * 3 + seed) % 4 < 2 else "#2a3868")


def sun(d, x, y, r=7, c="#ff9f4a", rays=True):
    disc(d, x, y, r, c, "#d9772a")
    if rays:
        for a in range(8):
            u, v = math.cos(a * math.pi / 4), math.sin(a * math.pi / 4)
            line(d, c, x + (r + 2) * u, y + (r + 2) * v, x + (r + 5) * u, y + (r + 5) * v)


def moon(d, x, y, r, back):
    disc(d, x, y, r, "#ffe7a8")
    disc(d, x + r // 2 + 1, y - r // 3, r, back)


def window(d, x, y, w=24, h=24, c="#1e2850", frame="#c48a5e"):
    """(x, y)는 왼쪽 위."""
    rect(d, x, y, x + w, y + h, frame)
    rect(d, x + 2, y + 2, x + w - 2, y + h - 2, c)


def bars(d, x, y, w=24, h=24, frame="#c48a5e"):
    line(d, frame, x + w // 2, y + 2, x + w // 2, y + h - 2)
    line(d, frame, x + 2, y + h // 2, x + w - 2, y + h // 2)


def steam(d, x, y, c="#ffffff"):
    line(d, c, x, y, x + 1, y - 2, x, y - 4, x + 1, y - 6)


def mug(d, x, y, c="#d95f78", hot=True):
    d.arc((x + 2, y - 7, x + 8, y - 2), 270, 90, fill=INK)
    rect(d, x - 4, y - 8, x + 4, y, c)
    line(d, "#6b4338", x - 3, y - 7, x + 3, y - 7)
    if hot:
        steam(d, x - 2, y - 10)
        steam(d, x + 2, y - 11)


def book(d, x, y, w=12, c="#ffffff", edge="#d95f78"):
    """펼친 책."""
    poly(d, edge, x - w - 1, y - 7, x, y - 3, x + w + 1, y - 7, x + w + 1, y, x, y + 3, x - w - 1, y)
    poly(d, c, x - w, y - 9, x, y - 6, x, y + 1, x - w, y - 2)
    poly(d, c, x + w, y - 9, x, y - 6, x, y + 1, x + w, y - 2)
    for i in range(2):
        line(d, "#b9a58a", x - w + 2, y - 6 + i * 2, x - 2, y - 4 + i * 2)
        line(d, "#b9a58a", x + w - 2, y - 6 + i * 2, x + 2, y - 4 + i * 2)


def stack(d, x, y, n=3, w=9, colors=("#d95f78", "#46a5bb", "#f6c453", "#8d6cda", "#6fbf5f")):
    for i in range(n):
        s = (i * 5) % 3 - 1
        rect(d, x - w + s, y - 4 - i * 4, x + w + s, y - i * 4, colors[i % len(colors)])
        line(d, "#fff4dc", x + w - 4 + s, y - 2 - i * 4, x + w - 1 + s, y - 2 - i * 4)


def shelf(d, x0, y, x1, seed=0, h=10):
    x, i = x0, seed
    while x < x1 - 2:
        w, k = 3 + i % 2, h - (i * 7) % 4
        rect(d, x, y - k, x + w, y, ("#d95f78", "#46a5bb", "#f6c453", "#8d6cda", "#6fbf5f", "#fff4dc")[(i * 5) % 6])
        x += w + 0 if i % 5 else w + 3
        i += 1
    d.rectangle((x0 - 2, y, x1 + 2, y + 2), fill="#a8694a", outline=INK)


def lamp(d, x, y, c="#f6c453", glow="#ffe7a8"):
    line(d, INK, x - 4, y, x + 4, y)
    line(d, INK, x, y, x, y - 10)
    poly(d, glow, x - 3, y - 11, x + 3, y - 11, x + 9, y - 1, x - 9, y - 1, o=None)
    line(d, INK, x, y, x, y - 10)
    line(d, INK, x - 4, y, x + 4, y)
    poly(d, c, x - 3, y - 18, x + 3, y - 18, x + 6, y - 11, x - 6, y - 11)


def clock(d, x, y, r=9, h=(0, -5), m=(4, 2), c="#fffaf0"):
    """(x, y)는 가운데."""
    disc(d, x, y, r + 1, "#c9722a", INK)
    disc(d, x, y, r - 1, c)
    for a in range(12):
        dots(d, "#8a4d12", (round(x + (r - 2) * math.sin(a * math.pi / 6)), round(y - (r - 2) * math.cos(a * math.pi / 6))))
    line(d, INK, x, y, x + h[0], y + h[1])
    line(d, "#d95f78", x, y, x + m[0], y + m[1])


def heart(d, x, y, s=1, c="#d95f78", o=INK):
    """(x, y)는 가운데. s는 크기."""
    r = 2 * s
    if o:
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            heart(d, x + dx, y + dy, s, o, None)
    d.ellipse((x - 2 * r, y - r - 1, x, y + r - 1), fill=c)
    d.ellipse((x, y - r - 1, x + 2 * r, y + r - 1), fill=c)
    d.polygon([(x - 2 * r, y), (x + 2 * r, y), (x, y + 2 * r)], fill=c)
    if o:
        dots(d, "#ffffff", (x - r - 1, y - r + 1), (x - r, y - r + 1))


def bubble(d, x0, y0, x1, y1, c="#ffffff", tail=1):
    d.rounded_rectangle((x0, y0, x1, y1), 3, fill=c, outline=INK)
    t = (x0 + x1) // 2 + tail * 4
    poly(d, c, t - 2, y1, t + 2, y1, t + tail * 3, y1 + 4)
    line(d, c, t - 1, y1, t + 1, y1)


def bust(d, x, y, coat="#46a5bb", hair="#5c3431", eyes="open", mouth="flat", long=False, skin="#ffd9b0"):
    """어깨까지 보이는 사람. y는 어깨 아래쪽, 높이는 약 32."""
    d.rounded_rectangle((x - 12, y - 11, x + 12, y + 6), 5, fill=coat, outline=INK)
    if long:
        d.rounded_rectangle((x - 10, y - 30, x + 10, y - 8), 6, fill=hair, outline=INK)
    rect(d, x - 3, y - 14, x + 3, y - 9, skin)
    d.rounded_rectangle((x - 8, y - 29, x + 8, y - 12), 5, fill=skin, outline=INK)
    d.pieslice((x - 9, y - 32, x + 9, y - 15), 175, 365, fill=hair, outline=INK)
    d.rectangle((x - 6, y - 24, x + 6, y - 22), fill=skin)
    for s in (-4, 4):
        if eyes == "open":
            d.rectangle((x + s - (s > 0), y - 21, x + s + (s < 0), y - 19), fill=INK)
        elif eyes == "shut":
            line(d, INK, x + s - 1, y - 19, x + s + 1, y - 19)
        elif eyes == "angry":
            line(d, INK, x + s - 1, y - 21 + (s < 0) * -1 + 0, x + s + 1, y - 21 + (s > 0) * -1)
            dots(d, INK, (x + s, y - 19))
    dots(d, "#f0a08a", (x - 6, y - 17), (x + 6, y - 17))
    if mouth == "smile":
        d.arc((x - 3, y - 19, x + 3, y - 14), 20, 160, fill=INK)
    elif mouth == "sad":
        d.arc((x - 3, y - 16, x + 3, y - 11), 200, 340, fill=INK)
    elif mouth == "open":
        d.rectangle((x - 1, y - 17, x + 1, y - 15), fill="#8b2f4c")
    else:
        line(d, INK, x - 1, y - 15, x + 1, y - 15)


def cat(d, x, y, c="#e8973f", side=1, sleep=False):
    if not sleep:
        line(d, INK, x - side * 6, y - 2, x - side * 10, y - 3, x - side * 11, y - 8, x - side * 9, y - 11, w=3)
        line(d, c, x - side * 6, y - 2, x - side * 10, y - 3, x - side * 11, y - 8, x - side * 9, y - 10)
    oval(d, x, y - 6, 9 if sleep else 7, 6, c)
    hx, hy = x + side * 5, y - (7 if sleep else 13)
    for s in (-1, 1):
        poly(d, c, hx + s * 5, hy - 2, hx + s * 5, hy - 8, hx + s, hy - 4)
    oval(d, hx, hy, 6, 5, c)
    for s in (-2, 2):
        line(d, INK, hx + s - (1 if sleep else 0), hy, hx + s, hy)
    dots(d, "#d95f78", (hx, hy + 2))


def bird(d, x, y, c="#46a5bb", wing="#1c5d75", side=1):
    poly(d, wing, x - side * 5, y - 7, x - side * 11, y - 2, x - side * 5, y - 2)
    oval(d, x, y - 6, 6, 5, c)
    oval(d, x + side * 4, y - 11, 4, 4, c)
    d.ellipse((x - side * 2 - 3, y - 8, x - side * 2 + 3, y - 3), fill=wing)
    dots(d, INK, (x + side * 5, y - 12))
    poly(d, "#f6c453", *((x + side * 8, y - 12, x + side * 11, y - 10, x + side * 8, y - 9)))


def fly(d, x, y, s=5, c="#ffffff"):
    """날개를 편 새."""
    poly(d, c, x - s * 2, y - s, x - 1, y - 1, x, y - s // 2, x + 1, y - 1, x + s * 2, y - s, x + s // 2, y + 2, x, y + s // 2 + 1, x - s // 2, y + 2)


def gull(d, x, y, c=INK):
    line(d, c, x - 3, y - 1, x, y + 1, x + 3, y - 1)


def boat(d, x, y, hull="#a8694a", sail="#ffffff", jib="#d95f78"):
    line(d, INK, x, y - 22, x, y - 5)
    poly(d, sail, x + 1, y - 22, x + 1, y - 7, x + 12, y - 7)
    poly(d, jib, x - 1, y - 18, x - 1, y - 7, x - 9, y - 7)
    poly(d, hull, x - 12, y - 5, x + 13, y - 5, x + 8, y + 1, x - 7, y + 1)


def bus(d, x, y, c="#d95f78", w=34):
    rect(d, x - w // 2, y - 19, x + w // 2, y - 3, c)
    d.rectangle((x - w // 2 + 1, y - 8, x + w // 2 - 1, y - 7), fill="#fff4dc")
    for i in range((w - 10) // 7):
        rect(d, x - w // 2 + 3 + i * 7, y - 16, x - w // 2 + 8 + i * 7, y - 10, "#c6ebf5")
    rect(d, x + w // 2 - 6, y - 16, x + w // 2 - 2, y - 4, "#c6ebf5")
    for s in (-1, 1):
        disc(d, x + s * w // 4, y - 3, 3, "#33384f", INK)
        dots(d, "#ffffff", (x + s * w // 4, y - 3))


def plane(d, x, y, c="#ffffff", tail="#d95f78"):
    poly(d, tail, x - 15, y - 10, x - 10, y - 10, x - 6, y - 3, x - 13, y - 3)
    d.rounded_rectangle((x - 15, y - 4, x + 15, y + 3), 3, fill=c, outline=INK)
    for i in range(6):
        dots(d, "#2f8fa8", (x - 9 + i * 3, y - 1))
    d.rectangle((x + 10, y - 2, x + 12, y - 1), fill="#2f8fa8")
    poly(d, "#c6d4e8", x - 3, y + 1, x + 4, y + 1, x - 4, y + 10, x - 8, y + 10)


def suitcase(d, x, y, c="#a8694a", w=20, h=14):
    d.arc((x - 4, y - h - 5, x + 4, y - h + 4), 180, 360, fill=INK)
    rect(d, x - w // 2, y - h, x + w // 2, y, c)
    for s in (-1, 1):
        line(d, "#6b4338", x + s * (w // 2 - 4), y - h + 1, x + s * (w // 2 - 4), y - 1)
    rect(d, x - 2, y - h // 2 - 2, x + 2, y - h // 2 + 1, "#f6c453")


def bowl(d, x, y, c="#d95f78", w=14):
    d.pieslice((x - w, y - 2 * w + 4, x + w, y), 0, 180, fill=c, outline=INK)
    rect(d, x - 5, y - 1, x + 5, y + 1, c)
    line(d, "#fff4dc", x - w + 3, y - w + 6, x + w - 3, y - w + 6)
    return y - w + 2


def bulb(d, x, y, r=8, on=True):
    """(x, y)는 유리 가운데."""
    if on:
        for a in range(8):
            u, v = math.cos(a * math.pi / 4), math.sin(a * math.pi / 4)
            line(d, "#ffd35c", x + (r + 3) * u, y + (r + 3) * v, x + (r + 5) * u, y + (r + 5) * v)
    rect(d, x - 3, y + r - 2, x + 3, y + r + 5, "#9aa9b8")
    line(d, "#5b6a7c", x - 2, y + r + 2, x + 2, y + r + 2)
    disc(d, x, y, r, "#ffe48a" if on else "#c2cad8", INK)
    d.ellipse((x - r // 2 - 1, y - r // 2 - 1, x, y), fill="#fff8d8")
    line(d, "#d9772a", x - 2, y + r - 2, x - 2, y + 1, x, y + 3, x + 2, y + 1, x + 2, y + r - 2)


def pencil(d, x, y, n=20, c="#f6c453"):
    """왼쪽 아래 (x, y)에 심이 닿은 연필."""
    poly(d, c, x + 3, y - 7, x + 7, y - 3, x + n + 4, y - n, x + n, y - n - 4)
    poly(d, "#fff4dc", x, y, x + 3, y - 7, x + 7, y - 3)
    poly(d, "#d95f78", x + n, y - n - 4, x + n + 4, y - n, x + n + 7, y - n - 3, x + n + 3, y - n - 7)
    dots(d, INK, (x, y), (x + 1, y - 1), (x + 1, y - 2), (x + 2, y - 1))


def paper(d, x0, y0, x1, y1, rows=4, c="#fffaf0"):
    rect(d, x0, y0, x1, y1, c)
    for i in range(rows):
        y = y0 + 4 + i * 4
        if y < y1 - 1:
            line(d, "#b9a58a", x0 + 3, y, x1 - 3 - (i * 5) % 7, y)


def lens(d, x, y, r=10, c="#d8f6fa"):
    """돋보기. (x, y)는 알 가운데."""
    line(d, INK, x + r * 0.7, y + r * 0.7, x + r + 9, y + r + 9, w=5)
    line(d, "#a8694a", x + r * 0.7 + 1, y + r * 0.7 + 1, x + r + 8, y + r + 8, w=3)
    disc(d, x, y, r + 1, "#f6c453", INK)
    disc(d, x, y, r - 1, c, INK)


def planet(d, x, y, r, c, ring=None, o=INK, stripe=None):
    disc(d, x, y, r, c, o)
    if stripe:
        line(d, stripe, x - r + 2, y - r // 3, x + r - 3, y - r // 3)
        line(d, stripe, x - r + 3, y + r // 3, x + r - 2, y + r // 3)
    if ring:
        d.arc((x - r * 2, y - r // 2 - 1, x + r * 2, y + r // 2 + 1), 320, 220, fill=ring)


def earth(d, x, y, r):
    disc(d, x, y, r, "#46a5dd", INK)
    k = r / 10
    for a, b, u, v in ((-6, -6, 1, 0), (-3, 0, 2, 6), (3, -5, 8, 1), (4, 3, 7, 6)):
        d.ellipse((x + a * k, y + b * k, x + u * k, y + v * k), fill="#6fbf5f")
    d.arc((x - r, y - r, x + r, y + r), 0, 360, fill=INK)
    line(d, "#ffffff", x - 5 * k, y - 8 * k, x - k, y - 9 * k)


def brain(d, x, y, r=11, c="#f0a0b0", c2=None):
    """(x, y)는 가운데."""
    c2 = c2 or c
    for s, k in ((-1, c), (1, c2)):
        for dx, dy, q in ((r * 0.45, -r * 0.4, r * 0.5), (r * 0.7, r * 0.1, r * 0.45), (r * 0.4, r * 0.45, r * 0.45)):
            disc(d, x + s * dx, y + dy, q, k, INK)
        d.ellipse(sorted_oval(x, y, s, r), fill=k)
        d.arc((x + s * r * 0.5 - 3, y - r * 0.4 - 2, x + s * r * 0.5 + 3, y - r * 0.4 + 3), 30, 230, fill="#8b2f4c")
        d.arc((x + s * r * 0.6 - 3, y + r * 0.2 - 2, x + s * r * 0.6 + 3, y + r * 0.2 + 3), 200, 20, fill="#8b2f4c")
    line(d, INK, x, y - r * 0.8, x, y + r * 0.8)


def sorted_oval(x, y, s, r):
    a, b = x + s * r * 0.15, x + s * r * 0.8
    return min(a, b), y - r * 0.5, max(a, b), y + r * 0.6


def flame(d, x, y, h=12):
    w = h // 2
    poly(d, "#e8573f", x - w, y - h // 3, x - w // 2, y - h * 2 // 3, x, y - h, x + w // 3, y - h * 2 // 3, x + w, y - h // 3, x + w // 2, y, x - w // 2, y)
    poly(d, "#ffb84a", x - w // 2, y - h // 4, x, y - h * 2 // 3, x + w // 2, y - h // 4, x + 1, y - 1, x - 1, y - 1, o=None)


def candle(d, x, y, h=10):
    rect(d, x - 2, y - h, x + 2, y, "#fff4dc")
    line(d, INK, x, y - h - 2, x, y - h)
    d.ellipse((x - 2, y - h - 8, x + 2, y - h - 2), fill="#ffb84a", outline="#e8573f")


def flag(d, x, y, h=14, c="#e8475f"):
    line(d, INK, x, y - h, x, y)
    poly(d, c, x, y - h, x + 9, y - h + 3, x, y - h + 7)


def phone(d, x, y, w=14, h=24, c="#96e4ee"):
    d.rounded_rectangle((x - w // 2, y - h, x + w // 2, y), 2, fill="#1b2440", outline=INK)
    d.rectangle((x - w // 2 + 2, y - h + 3, x + w // 2 - 2, y - 4), fill=c)
    dots(d, "#ffffff", (x, y - 2))


def ghost(d, x, y, c="#ffffff"):
    d.pieslice((x - 8, y - 22, x + 8, y - 6), 180, 360, fill=c, outline=INK)
    d.rectangle((x - 8, y - 14, x + 8, y - 3), fill=c)
    line(d, INK, x - 8, y - 14, x - 8, y - 2)
    line(d, INK, x + 8, y - 14, x + 8, y - 2)
    line(d, INK, x - 8, y - 2, x - 5, y - 5, x - 2, y - 2, x + 2, y - 5, x + 5, y - 2, x + 8, y - 5)
    for s in (-3, 3):
        d.rectangle((x + s, y - 15, x + s + (s > 0) - (s < 0) * 0, y - 13), fill=INK)
    dots(d, "#f0a08a", (x - 5, y - 11), (x + 6, y - 11))


def snow(d, seed, n=20, y0=26):
    import random

    r = random.Random(seed)
    for _ in range(n):
        dots(d, "#ffffff", (r.randint(X0 + 1, X1 - 1), r.randint(y0, Y1 - 6)))


def path(d, x, y, w, c="#f3dfb4"):
    """멀어지는 길. (x, y)는 소실점."""
    poly(d, c, x - 1, y, x + 1, y, x + w, Y1, x - w, Y1, o=None)


def cup(d, x, y, c="#ffffff", drink="#a8694a"):
    d.arc((x + 6, y - 10, x + 14, y - 3), 270, 100, fill=INK)
    d.pieslice((x - 10, y - 20, x + 10, y - 1), 0, 180, fill=c, outline=INK)
    oval(d, x, y - 11, 10, 2, drink)
    line(d, INK, x - 13, y, x + 13, y)
    line(d, c, x - 11, y - 1, x + 11, y - 1)


def fork(d, x, y, h=30, c="#dfe6f5"):
    line(d, INK, x, y - h + 8, x, y, w=3)
    for s in (-3, 0, 3):
        line(d, c, x + s, y - h, x + s, y - h + 7)
    line(d, c, x - 3, y - h + 7, x + 3, y - h + 7)
    line(d, c, x, y - h + 7, x, y - 1)


def spoon(d, x, y, h=30, c="#dfe6f5"):
    line(d, INK, x, y - h + 8, x, y, w=3)
    line(d, c, x, y - h + 8, x, y - 1)
    oval(d, x, y - h + 4, 4, 5, c)


def signpost(d, x, y, colors=("#d95f78", "#46a5bb")):
    rect(d, x - 1, y - 30, x + 1, y, "#8a5240")
    poly(d, colors[0], x - 3, y - 28, x + 9, y - 28, x + 13, y - 25, x + 9, y - 22, x - 3, y - 22)
    poly(d, colors[1], x + 3, y - 19, x - 9, y - 19, x - 13, y - 16, x - 9, y - 13, x + 3, y - 13)


def bench(d, x, y, c="#a8694a"):
    for yy in (y - 14, y - 10):
        rect(d, x - 14, yy, x + 14, yy + 2, c)
    rect(d, x - 15, y - 6, x + 15, y - 4, c)
    for s in (-11, 11):
        line(d, INK, x + s, y - 4, x + s, y)


def sprout(d, x, y, h=6):
    line(d, "#4e8a4a", x, y, x, y - h)
    d.ellipse((x - 5, y - h - 2, x, y - h + 1), fill="#6fbf5f", outline="#4e8a4a")
    d.ellipse((x, y - h - 3, x + 5, y - h), fill="#6fbf5f", outline="#4e8a4a")


def gear(d, x, y, r, c="#f6c453"):
    for a in range(8):
        u, v = math.cos(a * math.pi / 4), math.sin(a * math.pi / 4)
        px, py = x + (r + 1) * u, y + (r + 1) * v
        d.rectangle((px - 1, py - 1, px + 1, py + 1), fill=c, outline=INK)
    disc(d, x, y, r, c, INK)
    disc(d, x, y, max(r // 3, 1), "#fff4dc", INK)
