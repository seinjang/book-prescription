"""앱(mobile/)이 쓰는 그림과 약장 자료를 만든다. 약장이나 그림을 바꾸면 다시 돌린다: python3 art/mobile.py

아이폰은 그림을 키울 때 도트를 흐리게 만들어서, 화면에 보일 크기만큼 미리 키워 둔다.
"""

import json
import random
import shutil
import sys
from pathlib import Path

import draw as D
import icon
from PIL import Image, ImageDraw

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "server"))
from app.crisis import RISK  # noqa: E402
from app.libraries import REGIONS  # noqa: E402
from app.symptoms import GROUPS, SHELF, SYMPTOMS  # noqa: E402

H, O = D.H, D.O
WEB, APP = ROOT / "server/app/static", ROOT / "mobile"
OUT = APP / "assets/img"


def grow(im, times):
    return im.convert("RGBA").resize((im.width * times, im.height * times), 0)


def save(im, name):
    if im.getchannel("A").getextrema()[0] == 255:
        im = im.convert("RGB")
    small = im.quantize(256, method=Image.Quantize.FASTOCTREE if im.mode == "RGBA" else Image.Quantize.MEDIANCUT, dither=0)
    small.save(OUT / f"{name}.png", optimize=True)


def sheet(name, cells, across, times):
    """옆으로 긴 띠는 아이폰이 한 번에 그리기에 너무 길어서 여러 줄로 접는다."""
    im = Image.open(WEB / f"img/{name}.png").convert("RGBA")
    w, h = im.width // cells, im.height
    out = Image.new("RGBA", (w * across, h * -(-cells // across)))
    for i in range(cells):
        out.paste(im.crop((w * i, 0, w * i + w, h)), (i % across * w, i // across * h))
    save(grow(out, times), name)


def frame(height, back):
    """약장(cabinet.png) 아래에 이어 붙는 너비 130칸짜리 조각."""
    im = Image.new("RGBA", (130, height), H(back))
    return im, ImageDraw.Draw(im)


def posts(d, height):
    for x in (0, 125):
        d.rectangle((x, -1, x + 4, height), fill=H("#5c3431"), outline=H(O))
        d.line((x + 1, 0, x + 1, height), fill=H("#94604a"))


def books():
    """책을 꽂은 셋째 칸. 책 사이에 모래시계와 생쥐가 있다."""
    im, d = frame(38, "#191430")
    for x in range(6, 130, 17):
        d.line((x, 0, x, 38), fill=H("#221a40"))
    dice, floor = random.Random(11), 29
    colors = ["#d95f78", "#8d6cda", "#46a5bb", "#dfa03d", "#4e8a4a", "#c98a5e", "#5d8ac0", "#a82f48", "#e8dcc0"]
    x, last = 8, None
    while x < 120:
        if 44 <= x < 56 or 86 <= x < 100:  # 소품 자리
            x += 1
            continue
        w, h = dice.choice((5, 5, 6, 7)), dice.randint(17, 25)
        c = dice.choice([one for one in colors if one != last])
        last = c
        d.rectangle((x, floor - h, x + w, floor), fill=H(c), outline=H(O))
        d.line((x + 1, floor - h + 1, x + 1, floor - 1), fill=H("#ffffff") if c == "#e8dcc0" else tuple(min(255, v + 45) for v in H(c)[:3]))
        band = H("#ffe7a8") if c != "#e8dcc0" else H("#c9a06a")
        for y in (floor - h + 4, floor - 5):
            d.line((x + 1, y, x + w - 1, y), fill=band)
        x += w + (0 if dice.random() < 0.85 else 1)
    # 모래시계
    for y in (14, 28):
        d.rectangle((46, y, 55, y + 1), fill=H("#c98a4a"), outline=H(O))
    d.polygon([(47, 16), (54, 16), (51, 21), (54, 27), (47, 27), (50, 21)], fill=H("#cfeaf6"), outline=H(O))
    d.polygon([(49, 18), (52, 18), (51, 20), (50, 20)], fill=H("#f6c453"))
    d.polygon([(48, 26), (53, 26), (51, 24), (50, 24)], fill=H("#f6c453"))
    # 생쥐
    d.line((98, 28, 101, 26), fill=H("#f4a3a8"))
    d.ellipse((89, 20, 99, 29), fill=H("#b9c0d0"), outline=H(O))
    for ex in (89, 95):
        d.ellipse((ex - 1, 16, ex + 4, 21), fill=H("#b9c0d0"), outline=H(O))
        d.rectangle((ex + 1, 18, ex + 2, 19), fill=H("#f4a3a8"))
    d.point([(92, 23), (96, 23)], fill=H(O))
    d.point((94, 25), fill=H("#e0697c"))
    # 선반
    d.rectangle((0, floor + 1, 130, floor + 5), fill=H("#7a4a3c"))
    for y, c in ((floor + 1, "#c48a5e"), (floor + 5, "#4b2b2e"), (floor + 6, O)):
        d.line((0, y, 130, y), fill=H(c))
    for x in range(23, 130, 31):
        d.line((x, floor + 3, x + 7, floor + 3), fill=H("#5c3431"))
    posts(d, 38)
    return im


def doors():
    """맨 아래 문짝. 화면이 짧으면 아래가 잘리고, 단추가 이 위에 놓인다."""
    im, d = frame(130, "#4b2b2e")
    for x in (6, 66):
        d.rectangle((x, 1, x + 57, 134), fill=H("#7a4a3c"), outline=H(O))
        d.line((x + 1, 2, x + 56, 2), fill=H("#a8694a"))
        d.line((x + 1, 2, x + 1, 130), fill=H("#94604a"))
        d.rectangle((x + 5, 7, x + 52, 134), fill=H("#643b36"), outline=H("#4b2b2e"))
        d.line((x + 52, 7, x + 52, 130), fill=H("#94604a"))
        for y in range(16, 130, 19):
            for a in (12, 33):
                left = x + a + y // 19 % 2 * 8
                d.line((left, y, left + 6, y), fill=H("#573230"))
    for x in (59, 68):  # 손잡이
        d.ellipse((x - 1, 9, x + 3, 13), fill=H("#f6c453"), outline=H(O))
    posts(d, 130)
    return im


if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir(parents=True)
    names = {"cabinet": 9, "brew-scene": 10, "brew-ladle": 10, "brew-fire0": 10, "brew-fire1": 10, "brew-note": 9}
    names |= {f"brew-liq{i}": 10 for i in range(5)} | {f"ing{i}": 9 for i in range(22)} | {f"flag-{g}": 1 for g in GROUPS}
    names |= {f"{kind}-{s.slug}": 9 for s in SYMPTOMS for kind in ("potion", "open")}
    names |= {f"book-{b.cover}": 6 for books in SHELF.values() for b in books} | {f"book-blank-{g}": 6 for g in GROUPS}
    for name, times in names.items():
        save(grow(Image.open(WEB / f"img/{name}.png"), times), name)
    for name, cells, across, times in (
        ("cat-cabinet", 15, 4, 9), ("tail-cabinet", 4, 2, 9), ("cat-brew", 15, 4, 10), ("tail-brew", 4, 2, 10),
        ("aegi-shelf", 9, 3, 9), ("aegi-floor", 9, 3, 10), ("kkami-peek", 2, 2, 9), *((f"room-{g}", 4, 2, 9) for g in (*GROUPS, "study")),
    ):  # fmt: skip
        sheet(name, cells, across, times)
    save(grow(books(), 9), "shelf-books")
    save(grow(doors(), 9), "shelf-doors")
    for g in GROUPS:  # 벽돌은 화면에 되풀이해 까는 그림이라 크기를 이름에 적는다
        save(grow(Image.open(WEB / f"img/tile-{g}.png"), 9), f"tile-{g}@3x")

    shutil.copy(WEB / "img/kakao-login.png", OUT)  # 카카오 공식 그림이라 손대지 않는다

    icon.sized(icon.icon(), 1024).save(APP / "assets/icon.png", optimize=True)
    icon.sized(icon.icon(True), 1024).save(APP / "assets/icon-android.png", optimize=True)

    data = APP / "src/made"
    data.mkdir(parents=True, exist_ok=True)
    cabinet = {
        "risk": RISK.pattern,
        "regions": REGIONS,
        "groups": {key: {"name": g.name, "mark": g.mark, "base": g.base, "dark": g.dark, "light": g.light, "liquid": g.liquid} for key, g in GROUPS.items()},
        "symptoms": [{"slug": s.slug, "name": s.name, "group": s.group} for s in SYMPTOMS],
        "shelf": {slug: [b._asdict() for b in books] for slug, books in SHELF.items()},
    }
    (data / "cabinet.json").write_text(json.dumps(cabinet, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    lines = "".join(f'  "{p.stem.removesuffix("@3x")}": require("../../assets/img/{p.name.replace("@3x", "")}"),\n' for p in sorted(OUT.glob("*.png")))
    text = f"// art/mobile.py가 만든다. 직접 고치지 않는다\nexport const images: Record<string, number> = {{\n{lines}}};\n"
    (data / "images.ts").write_text(text, encoding="utf-8")
