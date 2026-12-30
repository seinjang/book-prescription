"""서버가 쓰는 그림을 만든다. 실행: python art/export.py <Galmuri ttf 폴더>"""

import os
import sys
import tempfile
from pathlib import Path

ART = Path(__file__).resolve().parent
ROOT = ART.parent
fonts = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(ART), str(ROOT / "server")]
os.chdir(tempfile.mkdtemp())  # 그림 모듈이 불러올 때 현재 폴더에 미리보기를 저장한다

import brew  # noqa: E402
import covers  # noqa: E402
import gift  # noqa: E402
import kitty  # noqa: E402
import potion  # noqa: E402
import rooms  # noqa: E402
import scenes  # noqa: E402
from app.symptoms import GROUPS, SHELF, SYMPTOMS  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

IMG = ROOT / "server/app/static/img"
BOLD = str(fonts / "Galmuri11-Bold.ttf")
for old in IMG.glob("book-*.png"):
    old.unlink()
bottles = [potion.bottle(i) for i in range(len(SYMPTOMS))]
potion.scene(glows=False).save(IMG / "cabinet.png")
for name, make, dx, dy in (("cabinet", lambda pose, step: potion.scene(2, False, pose, step), 0, 0), ("brew", brew.scene, 10, 35)):
    faces, tails = kitty.strips(make, dx, dy)
    faces.save(IMG / f"cat-{name}.png")
    tails.save(IMG / f"tail-{name}.png")
kitty.calm_strip(side=True).save(IMG / "aegi-shelf.png")
kitty.calm_strip(body=True).save(IMG / "aegi-floor.png")
kitty.peek().save(IMG / "kkami-peek.png")
rooms.library().save(IMG / "library.png")
rooms.strip("study").save(IMG / "room-study.png")
rooms.present(False).save(IMG / "potion-gift.png")
rooms.present(True).save(IMG / "open-gift.png")
for key, group in GROUPS.items():
    rooms.strip(key).save(IMG / f"room-{key}.png")
    rooms.tile(key).save(IMG / f"tile-{key}.png")
    flag = Image.open(IMG / f"flag-{key}.png").convert("RGBA").resize((32, 40), 0)
    rooms.blank(group, flag).save(IMG / f"book-blank-{key}.png")
for name, image in brew.build().items():
    if name in {"scene", "ladle", "fire0", "fire1", "note"} or name.startswith("liq"):
        image.save(IMG / f"brew-{name}.png")
for i, (_, image, _, _) in enumerate(gift.icons()):
    image.save(IMG / f"ing{i}.png")

def emblem(key):
    """장면을 아직 그리지 않은 책의 표지. 처방 문장만 새긴다."""
    flag = Image.open(IMG / f"flag-{key}.png").convert("RGB").resize((32, 40), 0)

    def scene(d):
        d.rectangle((covers.X0, covers.Y0, covers.X1, covers.Y1), fill=GROUPS[key].dark)
        covers.disc(d, 44, 75, 21, GROUPS[key].base, "#f6c453")
        for x in range(20):
            for y in range(20):
                if (x - 9.5) ** 2 + (y - 9.5) ** 2 < 85:
                    d.rectangle((25 + x * 2, 56 + y * 2, 26 + x * 2, 57 + y * 2), fill=flag.getpixel((6 + x, 9 + y)))

    return scene


def preview(bottle, group, line, path, top="지금 나에게 필요한 건", main=None, end="너는 지금 뭐가 필요하냥?"):
    small = Image.new("RGBA", (120, 63), "#191430")
    potion.glow(small, 30, 32, 28, group.base, 90)
    small.alpha_composite(bottle, (8, 5))
    ImageDraw.Draw(small).rectangle((0, 53, 120, 56), fill="#a8694a")
    card = small.resize((1200, 630), Image.Resampling.NEAREST)
    draw = ImageDraw.Draw(card)
    for y, text, size, bold, color in (
        (92, top, 48, False, "#ffffff"),
        (160, main or group.name, 144, True, group.light),
        (346, line, 48, True, "#ffffff"),
        (420, end, 48, False, "#f6c453"),
    ):
        font = ImageFont.truetype(str(fonts / ("Galmuri11-Bold.ttf" if bold else "Galmuri11.ttf")), size)
        draw.text((560, y), text, font=font, fill=color)
        assert 560 + draw.textlength(text, font=font) < 1180, text
    card.convert("RGB").quantize(64).save(path)


for i, symptom in enumerate(SYMPTOMS):
    bottles[i].save(IMG / f"potion-{symptom.slug}.png")
    potion.bottle(i, cork=False).save(IMG / f"open-{symptom.slug}.png")
    group = GROUPS[symptom.group]
    for book in SHELF.get(symptom.slug, []):
        if book.cover in covers.COVERS:
            scene, title = covers.COVERS[book.cover]
            font = ImageFont.truetype(BOLD, 12)
        else:
            scene = scenes.SCENES.get(book.cover[-5:]) or emblem(symptom.group)  # 책을 더하면 scenes.py에 장면도 그린다
            title, font = covers.wrap(book.title, fonts)
        covers.cover(scene, title, group, font).quantize(32).save(IMG / f"book-{book.cover}.png")
    preview(bottles[i], group, symptom.name, IMG / f"og-{symptom.slug}.png")

# 고민을 써서 받은 처방전은 증상 이름이 매번 달라 처방별로 하나씩만 만든다
for key, bottle in {"warmth": 5, "wisdom": 2, "adventure": 7, "courage": 1}.items():
    preview(bottles[bottle], GROUPS[key], "고양이 사서의 책 처방전", IMG / f"og-{key}.png")
preview(rooms.present(False), GROUPS["warmth"], "친구가 골라 보낸 책 한 권", IMG / "og-gift.png", "까미가 배달 왔다냥", "선물", "눌러서 풀어 보라냥")
