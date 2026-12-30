"""앱에 넣은 약장이 웹과 같은지 본다. 다르면 python3 art/mobile.py를 다시 돌린다."""

import json
from pathlib import Path

from app.crisis import RISK
from app.libraries import REGIONS
from app.symptoms import GROUPS, SHELF, SYMPTOMS

APP = Path(__file__).parents[2] / "mobile"


def test_app_has_the_same_cabinet():
    made = json.loads((APP / "src/made/cabinet.json").read_text(encoding="utf-8"))
    assert made["shelf"] == {slug: [book._asdict() for book in books] for slug, books in SHELF.items()}
    assert [(s["slug"], s["name"], s["group"]) for s in made["symptoms"]] == [(s.slug, s.name, s.group) for s in SYMPTOMS]
    assert made["regions"] == REGIONS
    assert made["risk"] == RISK.pattern
    assert {key: g["dark"] for key, g in made["groups"].items()} == {key: g.dark for key, g in GROUPS.items()}


def test_app_has_every_picture():
    pictures = {p.name.split(".")[0].removesuffix("@3x") for p in (APP / "assets/img").iterdir()}
    wanted = {f"book-{b.cover}" for books in SHELF.values() for b in books}
    wanted |= {f"book-blank-{g}" for g in GROUPS}
    wanted |= {f"{kind}-{s.slug}" for s in SYMPTOMS for kind in ("potion", "open")}
    assert wanted <= pictures
