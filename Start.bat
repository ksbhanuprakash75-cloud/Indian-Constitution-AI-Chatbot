@echo off
cd /d "%~dp0"
if not exist .env copy .env.example .env
where py >nul 2>&1
if errorlevel 1 (
  python app.py
) else (
  py -3 app.py
)
pause
