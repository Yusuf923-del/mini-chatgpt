@echo off
:: Quick launcher for Windows
call "%~dp0venv\Scripts\activate.bat" 2>nul
python "%~dp0chat.py"
pause