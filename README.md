# 책 처방전 (가칭)

고민이나 채우고 싶은 마음을 쓰면 분야마다 다른 역할의 책을 골라 주는 웹서비스. 현재는 도서 데이터 점검 단계.

## 도서 데이터 점검

Python 3.9 이상만 있으면 된다. 따로 설치할 것은 없다.

1. `.env.example`을 복사해 이름을 `.env`로 바꾼다.
2. `.env`를 메모장으로 열어 인증키를 `=` 뒤에 붙여 넣고 저장한다. 국립중앙도서관 키는 없으면 비워 둔다.
3. `run_check.bat`을 더블클릭한다. 터미널에서는 `python scripts/check_sources.py`를 실행한다.

1분쯤 뒤 표가 나오고 `docs/data-check-result.md`에 저장된다. 정보나루를 최대 110번쯤 호출한다.

`.env`는 커밋되지 않는다. 인증키를 채팅이나 이슈에 붙여 넣지 않는다.

## 테스트

`pip install pytest` 후 `python -m pytest scripts`
