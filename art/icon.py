"""앱 아이콘, 인터넷이 끊겼을 때의 그림, 인스타그램 프로필 사진. python3 art/icon.py <프로필을 둘 폴더>"""

import math
import sys
from pathlib import Path

import draw as D
import kitty as K
from PIL import Image, ImageDraw

H, O = D.H, D.O
IMG = Path(__file__).parents[1] / "server/app/static/img"


def star(d, x, y, c):
    d.line((x - 1, y, x + 1, y), fill=H(c))
    d.line((x, y - 1, x, y + 1), fill=H(c))


def rays(n, a, b, glow, spark, stars):
    im = Image.new("RGBA", (n, n))
    for y in range(n):
        for x in range(n):
            turn = (math.atan2(y - n / 2 - 2, x - n / 2 + 0.5) + math.pi) / (math.pi / 8)
            im.putpixel((x, y), H(b if int(turn + 0.5) % 2 else a))
    d = ImageDraw.Draw(im)
    m = n // 2
    d.ellipse((m - 17, m - 14, m + 16, m + 19), fill=H(glow))
    for x, y in stars:
        star(d, x, y, spark)
    return im


def reader(im, x, y, pose="idle"):
    """책 위로 내다보는 까미. 가로 30칸, 세로 41칸이고 (x, y)는 책 왼쪽 끝과 모자 꼭대기."""
    K.head(im, x - 14, y - 3, pose)
    d = ImageDraw.Draw(im)
    d.rectangle((x, y + 30, x + 29, y + 40), fill=H("#a82f48"), outline=H(O))
    for side in (((1, 27), (14, 29), (14, 38), (1, 36)), ((28, 27), (15, 29), (15, 38), (28, 36))):
        d.polygon([(x + a, y + b) for a, b in side], fill=H("#fffaf0"), outline=H(O))
    for row in (30, 32, 34):
        d.line((x + 4, y + row, x + 11, y + row + 1), fill=H("#cdb894"))
        d.line((x + 18, y + row + 1, x + 25, y + row), fill=H("#cdb894"))
    for paw in (3, 21):
        d.rounded_rectangle((x + paw, y + 25, x + paw + 5, y + 30), 2, fill=H(K.KKAMI["mask"]), outline=H(O))


def icon(mask=False):
    """mask면 가장자리가 둥글게 잘려도 까미가 남도록 여백을 두고 책상을 깐다."""
    n = 54 if mask else 44
    stars = ((11, 17), (43, 19), (45, 32)) if mask else ((7, 11), (37, 14), (39, 27))
    im = rays(n, "#f7b52e", "#ffc94d", "#ffe08a", "#ffffff", stars)
    if mask:
        d = ImageDraw.Draw(im)
        d.rectangle((0, 46, n, n), fill=H("#a8694a"))
        d.line((0, 46, n, 46), fill=H(O))
        d.line((0, 47, n, 47), fill=H("#c98a5e"))
    reader(im, 12 if mask else 7, 8 if mask else 3)
    return im


def closed():
    """도서관 문이 닫힌 밤, 책 위에서 조는 까미."""
    im = rays(54, "#231b4a", "#2a2158", "#3a2f74", "#ffe7a8", ((9, 13), (44, 11), (47, 26)))
    reader(im, 12, 9, "sleep")
    return im


def sized(im, size):
    big = im.resize((im.width * (1080 // im.width + 1),) * 2, 0)
    return big.resize((size, size), Image.LANCZOS).convert("RGB")


if __name__ == "__main__":
    for size in (180, 192, 512):
        sized(icon(), size).save(IMG / f"icon-{size}.png", optimize=True)
    sized(icon(True), 512).save(IMG / "icon-mask.png", optimize=True)
    closed().resize((270, 270), 0).convert("RGB").save(IMG / "offline.png", optimize=True)
    if len(sys.argv) > 1:
        sized(icon(), 1080).save(Path(sys.argv[1]) / "profile.png")
