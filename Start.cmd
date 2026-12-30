@echo off
cd /d "%~dp0"
py -3 -V >nul 2>&1
if not errorlevel 1 (
  py -3 agent.py
) else (
  python -V >nul 2>&1 || (echo Install Python 3 from https://www.python.org/downloads/windows/ and enable Add Python to PATH. & pause & exit /b 1)
  python agent.py
)
if errorlevel 1 pause
