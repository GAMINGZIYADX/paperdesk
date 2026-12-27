@echo off
cd /d "%~dp0"
if not defined PORT set PORT=5000
if not exist .venv\Scripts\python.exe (python -m venv .venv || goto failed)
.venv\Scripts\python -m pip install -q --disable-pip-version-check -r requirements.txt
if errorlevel 1 goto failed
echo Open http://127.0.0.1:%PORT%
.venv\Scripts\python app.py
if errorlevel 1 goto failed
exit /b 0
:failed
echo Paperdesk couldn't start. The message above says why.
pause
exit /b 1
