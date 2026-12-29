"""시험에서 AI를 대신한다."""

from app import engine
from app.engine import Need, Pick, Picks

QUERIES = dict.fromkeys(engine.GROUPS, "지친 마음")
BASE = {"risk": False, "ambiguous": False, "heavy": False, "group": "warmth", "symptom": "만성 방전", "summary": "지친 마음"}


def picks(*numbers):
    return Picks(picks=[Pick(number=n, reason="이유", dose="밤마다", side="잠이 옴") for n in numbers])


class FakeAI:
    """해석과 고르기를 차례로 답한다."""

    def __init__(self, *choices, **need):
        self.need = Need(**{**BASE, "avoid": [], "queries": QUERIES, **need})
        self.choices = list(choices)
        self.prompts = []

    def complete_json(self, client, system, user, schema):
        self.prompts.append(user)
        if schema is Need:
            return self.need.model_copy(), 0.001
        return (self.choices.pop(0) if self.choices else picks(1)), 0.001

    def embed(self, client, texts):
        return [[1.0] + [0.0] * 767 for _ in texts]
