@echo off
chcp 65001 >nul
set PYTHONUTF8=1
cd /d "%~dp0.."
where py >nul 2>nul
if %errorlevel%==0 (py -3 scripts\check_sources.py) else (python scripts\check_sources.py)
echo.
pause
