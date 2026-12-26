FROM python:3.12-slim
WORKDIR /srv
COPY server/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY server/app app
USER nobody
# 접속 기록에는 IP가 남으므로 끈다. 필요한 기록은 앱이 직접 남긴다.
CMD exec uvicorn app.main:app --host 0.0.0.0 --port "${PORT:-8000}" --no-access-log --proxy-headers --forwarded-allow-ips "*"
