@echo off
cd /d "%~dp0"
where py >nul 2>&1
if errorlevel 1 (echo Install Python from python.org first. & pause & exit /b 1)
echo Open http://127.0.0.1:8765/ in Edge. Keep this window open.
start "" "http://127.0.0.1:8765/"
py -m http.server 8765 --bind 127.0.0.1
pause
