"""앱(mobile/)이 쓰는 그림과 약장 자료를 만든다. 약장이나 그림을 바꾸면 다시 돌린다: python3 art/mobile.py

아이폰은 그림을 키울 때 도트를 흐리게 만들어서, 화면에 보일 크기만큼 미리 키워 둔다.
"""

import json
import shutil
import sys
from pathlib import Path

import icon
from PIL import Image

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "server"))
from app.symptoms import GROUPS, SHELF, SYMPTOMS  # noqa: E402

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


if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir(parents=True)
    names = {"cabinet": 9, "brew-scene": 10, "brew-ladle": 10, "brew-fire0": 10, "brew-fire1": 10, "brew-note": 9}
    names |= {f"brew-liq{i}": 10 for i in range(5)} | {f"ing{i}": 9 for i in range(22)} | {f"flag-{g}": 1 for g in GROUPS}
    names |= {f"{kind}-{s.slug}": 9 for s in SYMPTOMS for kind in ("potion", "open")}
    names |= {f"book-{b.cover}": 6 for books in SHELF.values() for b in books}
    for name, times in names.items():
        save(grow(Image.open(WEB / f"img/{name}.png"), times), name)
    for name, cells, across, times in (
        ("cat-cabinet", 15, 4, 9), ("tail-cabinet", 4, 2, 9), ("cat-brew", 15, 4, 10), ("tail-brew", 4, 2, 10),
        ("aegi-shelf", 9, 3, 9), ("aegi-floor", 9, 3, 10), ("kkami-peek", 2, 2, 9), *((f"room-{g}", 4, 2, 9) for g in GROUPS),
    ):  # fmt: skip
        sheet(name, cells, across, times)
    for g in GROUPS:  # 벽돌은 화면에 되풀이해 까는 그림이라 크기를 이름에 적는다
        save(grow(Image.open(WEB / f"img/tile-{g}.png"), 9), f"tile-{g}@3x")

    icon.sized(icon.icon(), 1024).save(APP / "assets/icon.png", optimize=True)
    icon.sized(icon.icon(True), 1024).save(APP / "assets/icon-android.png", optimize=True)

    data = APP / "src/made"
    data.mkdir(parents=True, exist_ok=True)
    cabinet = {
        "groups": {key: {"name": g.name, "mark": g.mark, "base": g.base, "dark": g.dark, "light": g.light, "liquid": g.liquid} for key, g in GROUPS.items()},
        "symptoms": [{"slug": s.slug, "name": s.name, "group": s.group} for s in SYMPTOMS],
        "shelf": {slug: [b._asdict() for b in books] for slug, books in SHELF.items()},
    }
    (data / "cabinet.json").write_text(json.dumps(cabinet, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    lines = "".join(f'  "{p.stem.removesuffix("@3x")}": require("../../assets/img/{p.name.replace("@3x", "")}"),\n' for p in sorted(OUT.glob("*.png")))
    text = f"// art/mobile.py가 만든다. 직접 고치지 않는다\nexport const images: Record<string, number> = {{\n{lines}}};\n"
    (data / "images.ts").write_text(text, encoding="utf-8")
