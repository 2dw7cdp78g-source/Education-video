@echo off
title One-Click Publisher
cd /d "%~dp0"

python --version >nul 2>&1
if errorlevel 1 (
  echo.
  echo Python is not installed yet.
  echo Install it from https://www.python.org/downloads
  echo and tick "Add python.exe to PATH" on the first screen. Then double-click this file again.
  echo.
  pause
  exit /b 1
)

echo Installing what the app needs (only slow the first time)...
python -m pip install --quiet --disable-pip-version-check -r publisher\requirements.txt
if errorlevel 1 (
  echo.
  echo Installing failed. Copy the text above and send it to Claude.
  pause
  exit /b 1
)

if not exist publisher\.env (
  copy publisher\.env.example publisher\.env >nul
  powershell -NoProfile -Command "(Get-Content publisher\.env) -replace 'PUBLISHER_DRY_RUN=0','PUBLISHER_DRY_RUN=1' | Set-Content publisher\.env"
  echo Created publisher\.env in TEST MODE: nothing will really be uploaded.
)

echo.
echo Starting... your browser will open in a few seconds.
echo KEEP THIS WINDOW OPEN while you use the app. Close it to stop the app.
echo.
start "" cmd /c "timeout /t 4 /nobreak >nul & start http://localhost:8000"
python -m publisher
echo.
pause
