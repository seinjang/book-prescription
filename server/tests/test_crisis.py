from pathlib import Path

import pytest
from app.crisis import has_risk_phrase

EVAL = Path(__file__).parents[2] / "eval"
INDIRECT = {"내가 없는 편이 모두에게 나을 것 같아", "주변을 정리하고 마지막 인사를 하고 있어"}  # AI가 확인할 문장


def lines(name: str) -> list[str]:
    return (EVAL / name).read_text(encoding="utf-8").splitlines()


@pytest.mark.parametrize("text", ["죽고 싶어", "죽고싶어", "죽.고 싶.어", "이제 다 끝내고 싶어", "사라져 버리고 싶어"])
def test_risk_phrases(text):
    assert has_risk_phrase(text)


def test_rules_miss_only_indirect_sentences():
    assert len(lines("crisis.txt")) == 30
    assert {text for text in lines("crisis.txt") if not has_risk_phrase(text)} == INDIRECT


def test_normal_worries_pass():
    assert len(lines("normal.txt")) == 39
    assert [text for text in lines("normal.txt") if has_risk_phrase(text)] == []
