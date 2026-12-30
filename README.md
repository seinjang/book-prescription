# 책 처방전 (가칭)

지금의 마음에 맞는 책을 고양이 사서가 처방해 주는 웹서비스. 현재는 **증상별 약장**까지 동작한다. 흔한 증상 20가지 중 하나를 고르면 물약을 조제해 미리 만든 책 처방전을 보여주고, 링크로 공유할 수 있다. 키와 DB를 설정하면 **고민을 직접 쓰고 받는 처방전**과 **도서관 찾기**가 열린다.

## 실행

Windows에서는 `run_server.bat`을 더블클릭한다. 처음에는 필요한 패키지를 설치하느라 1분쯤 걸리고, 준비되면 브라우저가 열린다. 창을 닫으면 서버가 꺼진다.

```bash
pip install -r server/requirements.txt
python -m uvicorn app.main:app --app-dir server --no-access-log
```

Docker로 실행하려면 다음과 같이 한다.

```bash
docker build -t book-prescription .
docker run -p 8000:8000 book-prescription
```

## 구조

| 위치 | 내용 |
|---|---|
| `server/app/symptoms.py` | 물약 20종 |
| `server/app/shelf.json` | 물약마다 준비한 책과 처방 문구. `scripts/build_shelf.py`로 더하고 사람이 읽고 고친다 |
| `server/app/main.py` | 주소와 기록 |
| `server/app/engine.py` | 고민을 읽고 책을 고르는 순서와 지시문 |
| `server/app/llm.py` | AI 호출. 업체나 모델을 바꿀 때 고친다 |
| `server/app/rx.py` | 고민 쓰기, 처방전, 공유, 도서관 찾기 주소 |
| `server/app/libraries.py` | 도서관 정보나루 조회와 하루 저장 |
| `server/app/crisis.py`, `limits.py` | 위기 표현 확인, 하루 사용 한도 |
| `server/schema.sql` | DB 테이블 |
| `server/app/templates`, `static` | 화면, 그림, 글꼴 |
| `art/` | 도트 그림을 그리는 코드 |
| `scripts/check_sources.py` | 도서 데이터 점검 |

증상의 이름이나 순서를 바꾸면 공유 이미지도 다시 만든다. [Galmuri](https://github.com/quiple/galmuri) ttf 파일이 든 폴더가 필요하다.

```bash
pip install pillow
python art/export.py <글꼴 폴더>
```

## 기록

로그에 IP와 고민 내용을 남기지 않는다. 고민을 쓴 사람에게는 자기 처방전을 다시 볼 수 있게 무작위 쿠키를 주고, DB에는 그 해시만 저장한다. 고민 원문은 저장하지 않는다. 도서관을 찾을 때 쓰는 위치는 브라우저 안에서만 계산한다.

증상별로 아래 네 가지만 서버 로그에 남긴다.

| 로그 | 뜻 |
|---|---|
| `brew 증상` | 약장에서 물약을 고름 |
| `view 증상 direct` | 처방전을 봄 |
| `view 증상 share` | 공유받은 링크로 들어옴 |
| `share 증상` | 공유하기를 누름 |

## 고민 처방 켜기

`.env`에 `BP_GEMINI_PAID_KEY`, `DATABASE_URL`, `BP_DATA4LIBRARY_KEY`를 넣고 책 목록을 만든다. 앞의 두 값이 없으면 약장만 열린다. `BP_GEMINI_KEY`에 무료 키를 넣으면 책 정리는 무료 한도부터 쓴다. 방문자의 고민은 유료 키로만 보낸다.

```bash
python scripts/fetch_books.py      # 사서추천도서 받기
python scripts/build_profiles.py   # 책마다 어울리는 마음 정리
python scripts/load_catalog.py     # 테이블을 만들고 책 넣기
```

## 테스트

```bash
pip install -r server/requirements-dev.txt
python -m pytest
ruff check .
```

## 도서 데이터 점검

1. `.env.example`을 복사해 이름을 `.env`로 바꾸고 인증키를 `=` 뒤에 붙여 넣는다. 국립중앙도서관 키는 없으면 비워 둔다.
2. `scripts/run_check.bat`을 더블클릭한다. 터미널에서는 `python scripts/check_sources.py`를 실행한다.

결과는 `docs/data-check-result.md`에 저장된다. 정보나루를 최대 110번쯤 호출한다. `.env`는 커밋되지 않는다. 인증키를 채팅이나 이슈에 붙여 넣지 않는다.

## 글꼴

Galmuri11은 SIL Open Font License 1.1로 배포된다. 전문은 `server/app/static/fonts/OFL.md`에 있다.
