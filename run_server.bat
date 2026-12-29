@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist .env copy .env.example .env >nul
if not exist .venv python -m venv .venv || goto end
.venv\Scripts\python -m pip install -q -r server\requirements.txt || goto end
start "" /b cmd /c "ping -n 4 127.0.0.1 >nul & start http://127.0.0.1:8000"
.venv\Scripts\python -m uvicorn app.main:app --app-dir server --port 8000 --no-access-log --env-file .env
:end
pause
