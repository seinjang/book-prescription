# 책 처방전 (가칭)

지금의 마음에 맞는 책을 고양이 사서가 처방해 주는 웹서비스. 현재는 **증상별 약장**까지 동작한다. 흔한 증상 10가지 중 하나를 고르면 물약을 조제해 미리 만든 책 처방전을 보여주고, 링크로 공유할 수 있다.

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
| `server/app/symptoms.py` | 증상, 책, 처방 문구. 내용을 바꿀 때는 이 파일만 고친다 |
| `server/app/main.py` | 주소와 기록 |
| `server/app/templates`, `static` | 화면, 그림, 글꼴 |
| `art/` | 도트 그림을 그리는 코드 |
| `scripts/check_sources.py` | 도서 데이터 점검 |

증상의 이름이나 순서를 바꾸면 공유 이미지도 다시 만든다. [Galmuri](https://github.com/quiple/galmuri) ttf 파일이 든 폴더가 필요하다.

```bash
pip install pillow
python art/export.py <글꼴 폴더>
```

## 기록

방문자를 구분하는 값(IP, 쿠키)은 남기지 않는다. 증상별로 아래 네 가지만 서버 로그에 남긴다.

| 로그 | 뜻 |
|---|---|
| `brew 증상` | 약장에서 물약을 고름 |
| `view 증상 direct` | 처방전을 봄 |
| `view 증상 share` | 공유받은 링크로 들어옴 |
| `share 증상` | 공유하기를 누름 |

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
