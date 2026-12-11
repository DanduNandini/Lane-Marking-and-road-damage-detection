@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  python -m venv .venv
  if errorlevel 1 (echo Python 3.10 or newer is required. Install Python and check Add Python to PATH. & pause & exit /b 1)
  .venv\Scripts\python.exe -m pip install -r requirements.txt
  if errorlevel 1 (echo Installation failed. Check your internet connection and Python installation. Delete .venv and retry. & pause & exit /b 1)
)
.venv\Scripts\python.exe -m streamlit run app.py
pause
