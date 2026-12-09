@echo off
title RBS Studio setup
cd /d "%~dp0"
echo.
echo This installs the tools that MAKE the videos (one time only, 10-20 minutes):
echo   Node.js, ffmpeg, the video renderer (Chromium) and the AI voice.
echo Keep this window open until it says DONE.
echo.

python --version >nul 2>&1
if errorlevel 1 (
  echo Python is not installed. Install it from https://www.python.org/downloads
  echo and tick "Add python.exe to PATH". Then double-click this file again.
  pause
  exit /b 1
)

set NEEDRESTART=0
where node >nul 2>&1
if errorlevel 1 (
  echo Installing Node.js...
  winget install -e --id OpenJS.NodeJS.LTS --accept-source-agreements --accept-package-agreements
  if errorlevel 1 goto nowinget
  set NEEDRESTART=1
)
where ffmpeg >nul 2>&1
if errorlevel 1 (
  echo Installing ffmpeg...
  winget install -e --id Gyan.FFmpeg --accept-source-agreements --accept-package-agreements
  if errorlevel 1 goto nowinget
  set NEEDRESTART=1
)
if "%NEEDRESTART%"=="1" (
  echo.
  echo Node.js / ffmpeg are installed. Windows needs a fresh window to see them:
  echo CLOSE this window and double-click setup-studio.bat ONE MORE TIME to finish.
  echo.
  pause
  exit /b 0
)

echo Installing Python parts (Claude, pictures, AI voice)...
python -m pip install --quiet --disable-pip-version-check -r publisher\requirements.txt kokoro-onnx soundfile numpy
if errorlevel 1 goto failed

echo Installing the video renderer...
pushd pipeline
call npm install --no-audit --no-fund
if errorlevel 1 (popd & goto failed)
call npx playwright install chromium
if errorlevel 1 (popd & goto failed)
popd

echo Downloading the AI voice model (about 350 MB, once)...
python -c "import sys; sys.path.insert(0, 'pipeline'); import tts; tts._model(); print('voice ready')"
if errorlevel 1 goto failed

echo.
echo DONE. Now double-click start-publisher.bat and open the Studio.
echo.
pause
exit /b 0

:nowinget
echo.
echo Automatic install did not work (winget is missing or was refused).
echo Install these two by hand, then double-click this file again:
echo   1. Node.js LTS: https://nodejs.org
echo   2. ffmpeg: https://www.gyan.dev/ffmpeg/builds  (or ask Claude for help)
pause
exit /b 1

:failed
echo.
echo Something failed. Copy the text above and send it to Claude.
pause
exit /b 1
