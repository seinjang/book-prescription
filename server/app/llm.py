"""AI 호출 창구. 업체나 모델을 바꿀 때는 이 파일만 고친다."""

import os

import httpx
from pydantic import BaseModel, ValidationError

URL = "https://generativelanguage.googleapis.com/v1beta/models"
MODEL = os.environ.get("BP_GEMINI_MODEL", "gemini-3.5-flash-lite")
EMBED_MODEL = "gemini-embedding-2"  # 바꾸면 책 벡터를 모두 다시 만들어야 한다
DIMENSIONS = 768  # schema.sql의 vector 크기와 같아야 한다
USD_PER_TOKEN = (0.30 / 1e6, 2.50 / 1e6)  # 입력, 출력
# 방문자의 고민은 유료 키로만 보낸다. 무료 등급에 보낸 글은 구글의 제품 개선에 쓰일 수 있다.
# 책 정리 스크립트만 load_env에서 무료 키를 앞에 넣는다
keys = ["BP_GEMINI_PAID_KEY"]
TIMEOUT = 8  # 보통 2~3초 걸린다. 멈춘 요청은 끊고 한 번 더 묻는다


class LLMError(Exception):
    """입력한 글이 섞이지 않도록 이유만 담는다."""


class QuotaError(LLMError):
    """사용 한도나 잔액이 다 됐다. 바로 다시 불러도 소용없다."""


def _post(client: httpx.Client, method: str, body: dict) -> dict:
    headers = {"x-goog-api-key": os.environ[keys[0]]}
    try:
        response = client.post(f"{URL}/{method}", json=body, headers=headers, timeout=TIMEOUT)
    except httpx.TimeoutException:
        return {}
    except httpx.HTTPError as error:
        raise LLMError(f"연결 실패: {type(error).__name__}") from None
    if response.status_code in (402, 429):
        if len(keys) > 1:
            keys.pop(0)
            return _post(client, method, body)
        raise QuotaError(f"한도 초과: {response.status_code}")
    if response.status_code >= 500:
        return {}  # 잠깐 붐빌 때가 있어 형식이 틀린 답처럼 한 번 더 묻는다
    if response.status_code != 200:
        raise LLMError(f"응답 오류: {response.status_code}")
    return response.json()


def complete_json(client: httpx.Client, system: str, user: str, schema: type[BaseModel]) -> tuple[BaseModel, float]:
    """정해진 형식의 답과 비용(달러)을 돌려준다. 실패하면 한 번만 다시 묻는다."""
    body = {
        "systemInstruction": {"parts": [{"text": system}]},
        "contents": [{"role": "user", "parts": [{"text": user}]}],
        "generationConfig": {"responseMimeType": "application/json", "responseJsonSchema": schema.model_json_schema()},
    }
    cost = 0.0
    for _ in range(2):
        data = _post(client, f"{MODEL}:generateContent", body)
        used = data.get("usageMetadata", {})
        cost += used.get("promptTokenCount", 0) * USD_PER_TOKEN[0]
        cost += (used.get("candidatesTokenCount", 0) + used.get("thoughtsTokenCount", 0)) * USD_PER_TOKEN[1]
        try:
            # 생각 과정이 앞에 붙어 올 수 있어 마지막 조각이 답이다
            return schema.model_validate_json(data["candidates"][0]["content"]["parts"][-1]["text"]), cost
        except (KeyError, IndexError, ValidationError):
            continue
    raise LLMError("두 번 물어도 쓸 수 있는 답이 없음")


def embed(client: httpx.Client, texts: list[str]) -> list[list[float]]:
    """글마다 벡터 하나를 돌려준다. 책은 document_text, 고민은 query_text로 감싼 글을 넣는다."""
    model = f"models/{EMBED_MODEL}"
    requests = [{"model": model, "content": {"parts": [{"text": t}]}, "outputDimensionality": DIMENSIONS} for t in texts]
    for _ in range(2):
        rows = _post(client, f"{EMBED_MODEL}:batchEmbedContents", {"requests": requests}).get("embeddings", [])
        vectors = [row.get("values", []) for row in rows]
        if len(vectors) == len(texts) and all(len(v) == DIMENSIONS for v in vectors):
            return vectors
    raise LLMError("두 번 물어도 쓸 수 있는 벡터가 없음")


def document_text(title: str, text: str) -> str:
    return f"title: {title} | text: {text}"


def query_text(text: str) -> str:
    return f"task: search result | query: {text}"
