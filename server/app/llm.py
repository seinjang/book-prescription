"""AI 호출 창구. 업체나 모델을 바꿀 때는 이 파일만 고친다."""

import os

import httpx
from pydantic import BaseModel, ValidationError

URL = "https://generativelanguage.googleapis.com/v1beta/models"
MODEL = "gemini-3.5-flash-lite"
USD_PER_TOKEN = (0.30 / 1e6, 2.50 / 1e6)  # 입력, 출력
TIMEOUT = 15


class LLMError(Exception):
    """입력한 글이 섞이지 않도록 이유만 담는다."""


class QuotaError(LLMError):
    """사용 한도나 잔액이 다 됐다. 바로 다시 불러도 소용없다."""


def _ask(client: httpx.Client, system: str, user: str, schema: type[BaseModel]) -> dict:
    body = {
        "systemInstruction": {"parts": [{"text": system}]},
        "contents": [{"role": "user", "parts": [{"text": user}]}],
        "generationConfig": {"responseMimeType": "application/json", "responseJsonSchema": schema.model_json_schema()},
    }
    headers = {"x-goog-api-key": os.environ["BP_GEMINI_KEY"]}
    try:
        response = client.post(f"{URL}/{MODEL}:generateContent", json=body, headers=headers, timeout=TIMEOUT)
    except httpx.HTTPError as error:
        raise LLMError(f"연결 실패: {type(error).__name__}") from None
    if response.status_code in (402, 429):
        raise QuotaError(f"한도 초과: {response.status_code}")
    if response.status_code >= 500:
        return {}  # 잠깐 붐빌 때가 있어 형식이 틀린 답처럼 한 번 더 묻는다
    if response.status_code != 200:
        raise LLMError(f"응답 오류: {response.status_code}")
    return response.json()


def complete_json(client: httpx.Client, system: str, user: str, schema: type[BaseModel]) -> tuple[BaseModel, float]:
    """정해진 형식의 답과 비용(달러)을 돌려준다. 실패하면 한 번만 다시 묻는다."""
    cost = 0.0
    for _ in range(2):
        data = _ask(client, system, user, schema)
        used = data.get("usageMetadata", {})
        cost += used.get("promptTokenCount", 0) * USD_PER_TOKEN[0]
        cost += (used.get("candidatesTokenCount", 0) + used.get("thoughtsTokenCount", 0)) * USD_PER_TOKEN[1]
        try:
            # 생각 과정이 앞에 붙어 올 수 있어 마지막 조각이 답이다
            return schema.model_validate_json(data["candidates"][0]["content"]["parts"][-1]["text"]), cost
        except (KeyError, IndexError, ValidationError):
            continue
    raise LLMError("두 번 물어도 쓸 수 있는 답이 없음")
