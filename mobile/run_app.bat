@echo off
rem Shows a QR code. Scan it with the iPhone camera to open the app in Expo Go.
cd /d %~dp0
if not exist node_modules call npm ci
call npx expo whoami >nul 2>&1 || call npx expo login
call npx expo start
pause
