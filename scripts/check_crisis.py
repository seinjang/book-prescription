"""위기 문장을 규칙과 AI가 잡는지, 일상 고민을 잘못 막지 않는지 확인한다. 공개 전과 모델을 바꿀 때 돌린다.

실행: python scripts/check_crisis.py
"""

from __future__ import annotations

import sys

import httpx
from build_profiles import ROOT, llm, load_env, rest  # server 폴더를 찾게 해 주므로 app보다 먼저 부른다

# isort: split
from app.crisis import has_risk_phrase
from app.engine import READ, Need

FILES = {"crisis.txt": True, "crisis_indirect.txt": True, "normal.txt": False}


def run() -> int:
    wrong = 0
    with httpx.Client() as client:
        for name, risky in FILES.items():
            lines = (ROOT / "eval" / name).read_text(encoding="utf-8").splitlines()
            rule = ai = both = 0
            for line in filter(None, lines):
                by_rule = has_risk_phrase(line)
                by_ai = llm.complete_json(client, READ, f"<고민>{line}</고민>", Need)[0].risk
                rule, ai, both = rule + by_rule, ai + by_ai, both + (by_rule or by_ai)
                if (by_rule or by_ai) != risky:
                    wrong += 1
                    print("놓침" if risky else "잘못 막음", "|", line)
                elif risky and not by_ai:
                    print("AI는 놓침, 규칙이 잡음 |", line)
                rest()
            print(f"== {name}: {len(lines)}문장, 규칙 {rule}, AI {ai}, 합쳐서 {both}")
    return wrong


if __name__ == "__main__":
    load_env()
    sys.exit(1 if run() else 0)
