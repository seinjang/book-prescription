"""인스타그램 프로필 사진과 게시물 그림을 만든다. 실행: python art/insta.py <Galmuri ttf 폴더> <저장할 폴더>"""

import os
import sys
import tempfile
from pathlib import Path

ART = Path(__file__).resolve().parent
ROOT = ART.parent
FONTS, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
sys.path[:0] = [str(ART), str(ROOT / "server")]
os.chdir(tempfile.mkdtemp())  # 그림 모듈이 불러올 때 현재 폴더에 미리보기를 저장한다

import kitty  # noqa: E402
import potion  # noqa: E402
from app.symptoms import GROUPS, SHELF, SYMPTOMS  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

IMG = ROOT / "server/app/static/img"
H, INK = potion.H, potion.O
W, T, K = 135, 180, 8  # 도트 한 칸이 8픽셀이라 1080x1440이 된다
CREAM, GOLD, PAPER, TEXT = "#fff4dc", "#f6c453", "#f0f4ea", "#17203a"
ORDER = {s.slug: i for i, s in enumerate(SYMPTOMS)}


def wall(a="#30264f", b="#231b3d"):
    im = Image.new("RGBA", (W, T), H(a))
    d = ImageDraw.Draw(im)
    for y in range(0, T, 8):
        for x in range(-(y // 8 % 2) * 9, W, 18):
            d.rectangle((x, y, x + 17, y + 7), fill=H(a), outline=H(b))
    return im


def group_wall(group):
    dark = H(group.dark)
    tone = lambda k: "#%02x%02x%02x" % tuple(int(v * k) for v in dark[:3])  # noqa: E731
    return wall(tone(0.62), tone(0.5))


def pic(name, k=1):
    im = Image.open(IMG / f"{name}.png").convert("RGBA")
    return im.resize((im.width * k, im.height * k), 0)


def put(im, part, cx, y):
    im.alpha_composite(part, (round(cx - part.width / 2), y))


def panel(im, x0, y0, x1, y1, fill=PAPER):
    d = ImageDraw.Draw(im)
    d.rectangle((x0 - 1, y0, x1 + 1, y1), fill=H(INK))
    d.rectangle((x0, y0 - 1, x1, y1 + 1), fill=H(INK))
    d.rectangle((x0, y0, x1, y1), fill=H(fill))


def shelf(im, y):
    d = ImageDraw.Draw(im)
    d.rectangle((0, y, W, y + 4), fill=H("#7a4a3c"))
    d.line((0, y, W, y), fill=H("#c48a5e"))
    d.line((0, y + 4, W, y + 4), fill=H("#4b2b2e"))
    d.line((0, y + 5, W, y + 5), fill=H(INK))


def kkami(pose="idle", k=1):
    im = Image.new("RGBA", (36, 36))
    kitty.head(im, -11, 1, pose)
    return im.resize((36 * k, 36 * k), 0)


def aegi(pose="idle", k=1):
    im = Image.new("RGBA", (36, 30))
    kitty.aegi(im, 9, 2, pose, True)
    return im.resize((36 * k, 30 * k), 0)


class Slide:
    def __init__(self, art):
        self.im = art.resize((W * K, T * K), 0).convert("RGB")
        self.d = ImageDraw.Draw(self.im)

    def text(self, y, words, size=48, color="#ffffff", bold=False, x=None, edge=None):
        """y와 x는 완성 그림의 픽셀. x가 없으면 가운데. 다음 줄의 y를 돌려준다."""
        font = ImageFont.truetype(str(FONTS / ("Galmuri11-Bold.ttf" if bold else "Galmuri11.ttf")), size)
        for line in words.split("\n"):
            width = self.d.textlength(line, font=font)
            left = round((W * K - width) / 2) if x is None else x
            assert left >= 60 and left + width <= W * K - 60, (line, left, width)
            if edge:
                for dx, dy in ((-8, 0), (8, 0), (0, -8), (0, 8)):
                    self.d.text((left + dx, y + dy), line, font=font, fill=edge)
            self.d.text((left, y), line, font=font, fill=color)
            y += round(size * 1.42)
        return y

    def book(self, cover, x, y):
        art = pic(f"book-{cover}", 6)
        self.im.paste(art, (x, y), art)

    def save(self, name):
        path = OUT / f"{name}.png"
        path.parent.mkdir(parents=True, exist_ok=True)
        self.im.quantize(128, dither=0).save(path, optimize=True)


def fold(words, size, room):
    """낱말 단위로 줄을 나눈다."""
    font = ImageFont.truetype(str(FONTS / "Galmuri11.ttf"), size)
    lines = [""]
    for word in words.split():
        joined = f"{lines[-1]} {word}".strip()
        if font.getlength(joined) <= room:
            lines[-1] = joined
        else:
            lines.append(word)
    return "\n".join(lines)


def ending(folder, number, words, group=None):
    art = group_wall(group) if group else wall()
    potion.glow(art, 67, 120, 50, "#7be06a", 40)
    put(art, kkami("happy", 2), 48, 88)
    put(art, aegi("happy", 2), 101, 100)
    shelf(art, 158)
    s = Slide(art)
    y = s.text(150, words, 84, GOLD, True)
    s.text(y + 40, "프로필 링크에서\n로그인 없이 바로 처방받아요", 48)
    s.text(1330, "책 처방전", 48, CREAM, True)
    s.save(f"{folder}/{number}")


def today(folder, slug, signs, ask):
    symptom, book = SYMPTOMS[ORDER[slug]], SHELF[slug][0]
    group = GROUPS[symptom.group]
    # 1장: 물약
    art = group_wall(group)
    potion.glow(art, 67, 104, 62, group.base, 110)
    put(art, potion.bottle(ORDER[slug]).resize((88, 96), 0), 67, 54)
    shelf(art, 149)
    s = Slide(art)
    s.text(110, "오늘의 물약", 60, group.light, True)
    s.text(210, symptom.name.replace("|", "\n") if len(symptom.name) < 9 else split(symptom.name), 108, "#ffffff", True, edge=INK)
    s.text(1300, "이런 적 있으면 옆으로 넘겨라냥", 48, CREAM)
    s.save(f"{folder}/1")
    # 2장: 증상
    art = group_wall(group)
    panel(art, 8, 34, 126, 128)
    put(art, kkami("listen"), 26, 137)
    s = Slide(art)
    s.text(120, "혹시 이런 증상 있냥?", 72, "#ffffff", True)
    y = 325
    for sign in signs:
        s.d.rectangle((104, y + 10, 152, y + 58), fill="#ffffff", outline=TEXT, width=8)
        s.d.line((114, y + 32, 126, y + 48, 158, y), fill=group.base, width=12)
        y = s.text(y, fold(sign, 60, 780), 60, TEXT, x=190) + 40
    s.text(1160, "하나라도 해당되면\n처방이 필요하다냥", 48, CREAM, x=390)
    s.save(f"{folder}/2")
    # 3장: 처방
    art = group_wall(group)
    why = fold(book.why, 48, 880)
    panel(art, 8, 24, 126, 138 + 9 * why.count("\n") + 9 * sum(fold(w, 48, 690).count("\n") for w in (book.dose, book.side)))
    s = Slide(art)
    s.book(book.cover, 100, 215)
    s.text(80, f"처방: {group.name}", 72, group.light, True)
    y = s.text(330, fold(book.title.split(" : ")[0], 60, 330), 60, TEXT, True, x=650)
    s.text(y + 16, fold(book.author, 48, 330), 48, "#46516b", x=650)
    y = s.text(866, why, 48, TEXT, x=100) + 20
    for name, words in (("복용법", book.dose), ("부작용", book.side)):
        s.text(y, name, 48, group.dark, True, x=100)
        y = s.text(y, fold(words, 48, 690), 48, TEXT, x=290) + 6
    assert y < 1400, y
    s.save(f"{folder}/3")
    ending(folder, 4, ask, group)


def split(name):
    """물약 이름을 비슷한 길이의 두 줄로 나눈다."""
    words = name.split()
    cut = min(range(1, len(words)), key=lambda i: abs(len(" ".join(words[:i])) - len(" ".join(words[i:]))))
    return " ".join(words[:cut]) + "\n" + " ".join(words[cut:])


def profile():
    im = Image.new("RGBA", (45, 45), H("#1c5d75"))
    potion.glow(im, 22, 24, 24, "#96d9e4", 120)
    for x, y in ((9, 10), (36, 12), (5, 20)):
        ImageDraw.Draw(im).point([(x, y), (x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)], fill=H("#ffe7a8"))
    im.alpha_composite(kkami("idle"), (4, 3))
    OUT.mkdir(parents=True, exist_ok=True)
    im.resize((1080, 1080), 0).convert("RGB").save(OUT / "profile.png")


def hello():
    # 1장
    art = Image.new("RGBA", (W, T), H("#191430"))
    scene = potion.scene(2, False)
    art.paste(scene, (2, 34))
    art.paste(wall().crop((0, 0, W, 34)), (0, 0))
    d = ImageDraw.Draw(art)
    for x in (0, 1, 132, 133, 134):
        d.line((x, 34, x, T), fill=H("#231b3d"))
    for i, slug in enumerate(("two-am", "salary-gone", "museum-door", "from-tomorrow", "overthinking", "pet-longing")):
        art.alpha_composite(potion.bottle(ORDER[slug]).resize((33, 36), 0), (2 + 9 + i % 3 * 40, 34 + 55 + i // 3 * 48))
    art.alpha_composite(pic("aegi-shelf").crop((0, 0, 34, 24)), (94, 72))
    s = Slide(art)
    s.text(90, "어디가 불편하냥?", 108, "#ffffff", True, edge=INK)
    s.text(400, "고민에 맞는 책을\n처방하는 도서관", 48, CREAM, x=520)
    s.save("1-hello/1")
    # 2장
    art = wall()
    names = ("sunday-sigh", "salary-gone", "from-tomorrow", "blanket-kick", "no-hobby", "messy-desk")
    for i, slug in enumerate(names):
        x, y = 34 + i % 2 * 67, 25 + i // 2 * 47
        potion.glow(art, x, y + 20, 22, GROUPS[SYMPTOMS[ORDER[slug]].group].base, 90)
        put(art, potion.bottle(ORDER[slug]).resize((33, 36), 0), x, y)
        panel(art, x - 31, y + 37, x + 31, y + 44, "#f3dfb4")
    s = Slide(art)
    s.text(90, "내 이야기 같은 증상은?", 72, "#ffffff", True)
    font = ImageFont.truetype(str(FONTS / "Galmuri11-Bold.ttf"), 36)
    for i, slug in enumerate(names):
        name = SYMPTOMS[ORDER[slug]].name
        cx, y = (34 + i % 2 * 67) * K, (25 + i // 2 * 47 + 37) * K + 12
        s.d.text((cx - s.d.textlength(name, font=font) / 2, y), name, font=font, fill=TEXT)
    s.text(1335, "물약은 모두 40가지", 48, CREAM)
    s.save("1-hello/2")
    # 3장
    book, group = SHELF["sunday-sigh"][0], GROUPS["warmth"]
    art = group_wall(group)
    panel(art, 8, 50, 126, 172)
    s = Slide(art)
    s.book(book.cover, 100, 460)
    s.text(90, "물약을 고르면\n책을 처방해 준다냥", 84, "#ffffff", True)
    y = s.text(610, fold(book.title, 60, 330), 60, TEXT, True, x=650)
    s.text(y + 16, book.author, 48, "#46516b", x=650)
    for y, name, words in ((1140, "복용법", book.dose), (1240, "부작용", book.side)):
        s.text(y, name, 48, group.dark, True, x=100)
        s.text(y, words, 48, TEXT, x=290)
    s.save("1-hello/3")
    # 4장
    art = wall("#4b2736", "#3d1f2c")
    panel(art, 8, 50, 126, 118, "#fff6de")
    d = ImageDraw.Draw(art)
    for y in range(78, 117, 9):
        d.line((13, y, 121, y), fill=H("#e0c9a0"))
    put(art, kkami("nod"), 100, 128)
    s = Slide(art)
    s.text(90, "내 고민을\n직접 써도 된다냥", 84, "#ffffff", True)
    s.text(430, "까미 사서에게", 60, "#8b2f4c", True, x=110)
    for i, line in enumerate(("이직하고 싶은데", "이력서만 열면", "자꾸 닫게 돼요")):
        s.text(560 + i * 72, line, 48, TEXT, x=110)
    s.text(1010, "로그인 없이\n하루 3번까지 무료\n쓴 글은 저장하지 않아요", 48, CREAM, x=100)
    s.save("1-hello/4")
    ending("1-hello", 5, "당신의 증상은\n무엇이냥?")


def cats():
    art = wall()
    potion.glow(art, 67, 110, 64, "#f6c453", 50)
    put(art, kkami("idle", 2), 40, 76)
    put(art, aegi("idle", 2), 98, 88)
    shelf(art, 146)
    s = Slide(art)
    s.text(120, "우리 도서관\n사서를 소개한다냥", 96, "#ffffff", True, edge=INK)
    s.text(1290, "까미와 애기", 60, GOLD, True)
    s.save("2-cats/1")
    for number, name, role, art_of, facts, color in (
        (2, "까미", "샴고양이, 책 처방 사서", lambda: kkami("happy", 3), ("말이 많다. 정말 많다", "사람을 졸졸 쫓아다닌다", "읽고 있으면 옆에 와서 앉는다"), GROUPS["wisdom"]),
        (3, "애기", "터키시앙고라, 말없는 조수", lambda: aegi("happy", 3), ("하루의 절반은 잔다", "쓰다듬으면 좋아한다", "너무 좋으면 살짝 문다"), GROUPS["adventure"]),
    ):
        art = group_wall(color)
        potion.glow(art, 67, 62, 58, color.light, 80)
        part = art_of()
        put(art, part, 67, 104 - part.getbbox()[3])
        shelf(art, 103)
        panel(art, 8, 138, 126, 172)
        s = Slide(art)
        s.text(890, name, 96, "#ffffff", True)
        s.text(1020, role, 48, color.light, True)
        y = 1130
        for fact in facts:
            y = s.text(y, fact, 48, TEXT, x=110) + 10
        s.save(f"2-cats/{number}")
    ending("2-cats", 4, "까미파냥\n애기파냥?")


profile()
hello()
cats()
today("3-from-tomorrow", "from-tomorrow", ("“내일부터 진짜 한다”를 오늘도 말했다", "할 일 목록은 있는데 시작한 일은 없다", "운동복은 샀고 운동은 안 했다"), "올해는 뭘\n미루고 있냥?")
today("4-sunday-sigh", "sunday-sigh", ("일요일 오후 5시부터 말수가 줄어든다", "내일 입을 옷을 생각하다 한숨이 나온다", "월요일이 유난히 자주 온다"), "일요일 저녁\n뭐 하고 있냥?")
today("5-salary-gone", "salary-gone", ("월급날 저녁, 통장이 다시 가벼워졌다", "분명 큰돈은 안 썼는데 이상하다", "카드값 문자는 읽지 않고 넘긴다"), "월급은\n며칠 만에 갔냥?")
today("6-museum-door", "museum-door", ("전시장에서 그림보다 설명을 오래 본다", "뭘 봐야 할지 몰라 빨리 걷는다", "결국 기념품 가게가 제일 재미있었다"), "좋아하는\n그림이 있냥?")
