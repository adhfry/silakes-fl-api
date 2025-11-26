@echo off
REM Script untuk menjalankan aplikasi di Windows dengan Virtual Environment

echo Starting SiLAKES File Utility API...
echo.

REM Check if venv exists
if not exist ".venv\" (
    echo Virtual environment not found. Creating...
    python -m venv .venv
    echo Installing dependencies...
    call .venv\Scripts\activate.bat
    python -m pip install --upgrade pip --quiet
    pip install -r requirements.txt --quiet
    echo Virtual environment setup complete!
    echo.
) else (
    echo Activating virtual environment...
    call .venv\Scripts\activate.bat
)

REM Create uploads directory
if not exist "uploads" mkdir uploads

REM Run application
echo.
echo Virtual Environment: ACTIVE
echo Server will run on http://localhost:5050
echo Press Ctrl+C to stop
echo.

python app.py

pause
