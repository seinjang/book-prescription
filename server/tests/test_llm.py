import json

import httpx
import pytest
from app import llm
from pydantic import BaseModel


class Answer(BaseModel):
    word: str


def client(*replies):
    """차례로 답하는 가짜 AI. 부른 횟수는 calls에 쌓인다."""
    calls = []

    def handle(request):
        calls.append(request)
        reply = replies[len(calls) - 1]
        if isinstance(reply, Exception):
            raise reply
        if isinstance(reply, int):
            return httpx.Response(reply, json={})
        usage = {"promptTokenCount": 1_000_000, "candidatesTokenCount": 0}
        return httpx.Response(200, json={"candidates": [{"content": {"parts": [{"text": reply}]}}], "usageMetadata": usage})

    return httpx.Client(transport=httpx.MockTransport(handle)), calls


@pytest.fixture(autouse=True)
def key(monkeypatch):
    monkeypatch.setenv("BP_GEMINI_KEY", "free-key")
    monkeypatch.setenv("BP_GEMINI_PAID_KEY", "test-key")


def test_returns_answer_and_cost():
    http, calls = client(json.dumps({"word": "안녕"}))
    answer, cost = llm.complete_json(http, "s", "u", Answer)
    assert answer.word == "안녕" and cost == pytest.approx(0.30)
    assert "test-key" not in str(calls[0].url)


def test_retry_once_counts_both_costs():
    http, _ = client("{}", json.dumps({"word": "안녕"}))
    assert llm.complete_json(http, "s", "u", Answer)[1] == pytest.approx(0.60)


def test_busy_server_is_asked_again():
    http, _ = client(503, json.dumps({"word": "안녕"}))
    assert llm.complete_json(http, "s", "u", Answer)[0].word == "안녕"


def test_bad_format_twice_is_error():
    http, calls = client("{}", "글자", "{}")
    with pytest.raises(llm.LLMError):
        llm.complete_json(http, "s", "u", Answer)
    assert len(calls) == 2


@pytest.mark.parametrize("status, error", [(402, llm.QuotaError), (429, llm.QuotaError), (400, llm.LLMError)])
def test_http_errors(status, error):
    with pytest.raises(error):
        llm.complete_json(client(status)[0], "s", "u", Answer)


def test_server_uses_only_paid_key():
    http, calls = client(json.dumps({"word": "안녕"}))
    llm.complete_json(http, "s", "u", Answer)
    assert [call.headers["x-goog-api-key"] for call in calls] == ["test-key"]


def test_scripts_move_to_paid_key_when_free_runs_out(monkeypatch):
    monkeypatch.setattr(llm, "keys", ["BP_GEMINI_KEY", "BP_GEMINI_PAID_KEY"])
    word = json.dumps({"word": "안녕"})
    http, calls = client(word, 429, word, word, 429)
    for _ in range(3):
        llm.complete_json(http, "s", "u", Answer)
    with pytest.raises(llm.QuotaError):
        llm.complete_json(http, "s", "u", Answer)
    assert [call.headers["x-goog-api-key"] for call in calls] == ["free-key", "free-key", "test-key", "test-key", "test-key"]


def test_embed_rejects_missing_vectors(monkeypatch):
    monkeypatch.setattr(llm, "DIMENSIONS", 2)
    replies = iter([{"embeddings": [{"values": [1, 0]}]}, {"embeddings": [{"values": [1, 0]}, {"values": [0, 1]}]}])
    http = httpx.Client(transport=httpx.MockTransport(lambda request: httpx.Response(200, json=next(replies))))
    assert llm.embed(http, ["가", "나"]) == [[1, 0], [0, 1]]


def test_failures_hide_input():
    http, calls = client(httpx.ReadTimeout("비밀 고민"), httpx.ReadTimeout("비밀 고민"))
    with pytest.raises(llm.LLMError) as caught:
        llm.complete_json(http, "s", "비밀 고민", Answer)
    assert "비밀" not in str(caught.value) and len(calls) == 2
    with pytest.raises(llm.LLMError) as caught:
        llm.complete_json(client(httpx.ConnectError("비밀 고민"))[0], "s", "비밀 고민", Answer)
    assert "비밀" not in str(caught.value) and caught.value.__suppress_context__
