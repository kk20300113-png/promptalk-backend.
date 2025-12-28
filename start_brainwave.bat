@echo off
setlocal EnableDelayedExpansion
cd /d "%~dp0"

echo ==========================================
echo       Brainwave Launcher
echo ==========================================
echo.

if not exist .env (
    echo First time setup: We need your OpenAI API Key.
    echo Get it from: https://platform.openai.com/api-keys
    echo.
    set /p API_KEY="Paste your OpenAI API Key here: "
    echo OPENAI_API_KEY=!API_KEY!> .env
    echo.
    echo .env configuration file created!
)

if not exist venv (
    echo Virtual environment not found!
    echo Attempting to install...
    python -m venv venv
    call venv\Scripts\activate
    pip install -r requirements.txt
) else (
    call venv\Scripts\activate
)

echo.
echo Starting Brainwave Server...
echo Once you see "Uvicorn running on http://0.0.0.0:3005", open your browser.
echo Access URL: http://localhost:3005
echo.
echo Press Ctrl+C to stop the server.
echo.

uvicorn realtime_server:app --host 0.0.0.0 --port 3005 --reload

pause
