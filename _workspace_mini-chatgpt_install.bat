@echo off
:: ─────────────────────────────────────────────────────────────
::  Mini ChatGPT CLI - Ultimate Edition
::  Install Script for Windows
:: ─────────────────────────────────────────────────────────────

title Mini ChatGPT CLI - Ultimate Edition Installer
color 0B

echo.
echo ╔══════════════════════════════════════════════════════╗
echo ║    🤖  Mini ChatGPT CLI - Ultimate Edition           ║
echo ║                   Installer                          ║
echo ╚══════════════════════════════════════════════════════╝
echo.

:: ── Check Python ─────────────────────────────────────────────
python --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Python is not installed or not in PATH.
    echo [INFO]  Download Python 3.8+ from: https://www.python.org/downloads/
    echo [INFO]  IMPORTANT: Check "Add Python to PATH" during installation!
    pause
    exit /b 1
)
for /f "tokens=*" %%i in ('python --version') do set PYVER=%%i
echo [OK] %PYVER% found

:: ── Check pip ─────────────────────────────────────────────────
python -m pip --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo [ERROR] pip is not available.
    echo [INFO]  Try: python -m ensurepip --upgrade
    pause
    exit /b 1
)
echo [OK] pip found

:: ── Virtual environment ───────────────────────────────────────
echo.
echo [INFO] Setting up virtual environment...
python -m venv venv
IF %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to create virtual environment.
    pause
    exit /b 1
)
call venv\Scripts\activate.bat
echo [OK] Virtual environment created

:: ── Upgrade pip ───────────────────────────────────────────────
echo [INFO] Upgrading pip...
python -m pip install --upgrade pip -q

:: ── Install dependencies ──────────────────────────────────────
echo [INFO] Installing Python dependencies...
echo [INFO] This may take a few minutes...
python -m pip install -r requirements.txt -q

IF %ERRORLEVEL% NEQ 0 (
    echo [WARN] Some packages may have failed. Trying core packages only...
    python -m pip install openai colorama python-dotenv duckduckgo-search pandas pillow PyMuPDF SpeechRecognition pyttsx3 -q
)

echo [OK] Dependencies installed!

:: ── Create .env if not exists ─────────────────────────────────
IF NOT EXIST ".env" (
    copy .env.example .env >nul
    echo [INFO] .env file created. Add your OpenAI API key inside.
)

:: ── Create run.bat ────────────────────────────────────────────
echo @echo off > run.bat
echo title Mini ChatGPT CLI >> run.bat
echo call "%~dp0venv\Scripts\activate.bat" >> run.bat
echo python "%~dp0chat.py" >> run.bat
echo pause >> run.bat

echo.
echo ╔══════════════════════════════════════════════════════╗
echo ║   ✅  Installation Complete!                         ║
echo ╚══════════════════════════════════════════════════════╝
echo.
echo  Features installed:
echo    [OK] Core Chat          [OK] Web Search
echo    [OK] File Q^&A           [OK] Data Analysis
echo    [OK] Image Analysis     [OK] Voice I/O
echo.
echo  To start chatting:
echo    run.bat   or   python chat.py
echo.
pause