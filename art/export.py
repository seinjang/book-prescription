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
import potion  # noqa: E402
from app.symptoms import GROUPS, SYMPTOMS  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

IMG = ROOT / "server/app/static/img"
bottles = [potion.bottle(i) for i in range(10)]
potion.scene(rows=3, glows=False).save(IMG / "cabinet.png")
for name, image in brew.build().items():
    if name in {"scene", "ladle", "fire0", "fire1", "note"} or name.startswith("liq"):
        image.save(IMG / f"brew-{name}.png")
for i, (_, image, _, _) in enumerate(gift.icons()):
    image.save(IMG / f"ing{i}.png")

for i, symptom in enumerate(SYMPTOMS):
    bottles[i].save(IMG / f"potion-{symptom.slug}.png")
    group = GROUPS[symptom.group]
    covers.cover(symptom.slug, group, str(fonts / "Galmuri11-Bold.ttf")).save(IMG / f"book-{symptom.slug}.png")
    small = Image.new("RGBA", (120, 63), "#191430")
    potion.glow(small, 30, 32, 28, group.base, 90)
    small.alpha_composite(bottles[i], (8, 5))
    ImageDraw.Draw(small).rectangle((0, 53, 120, 56), fill="#a8694a")
    card = small.resize((1200, 630), Image.Resampling.NEAREST)
    draw = ImageDraw.Draw(card)
    for y, text, size, bold, color in (
        (92, "지금 나에게 필요한 건", 48, False, "#ffffff"),
        (160, group.name, 144, True, group.light),
        (346, symptom.name, 48, True, "#ffffff"),
        (420, "너는 지금 뭐가 필요하냥?", 48, False, "#f6c453"),
    ):
        font = ImageFont.truetype(str(fonts / ("Galmuri11-Bold.ttf" if bold else "Galmuri11.ttf")), size)
        draw.text((560, y), text, font=font, fill=color)
        assert 560 + draw.textlength(text, font=font) < 1180, text
    card.convert("RGB").quantize(64).save(IMG / f"og-{symptom.slug}.png")
