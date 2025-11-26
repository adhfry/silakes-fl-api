@echo off
REM Script untuk mengaktifkan virtual environment

if not exist ".venv\" (
    echo Virtual environment not found!
    echo Please run: python -m venv .venv
    pause
    exit /b 1
)

echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo.
echo Virtual environment activated!
echo To deactivate, type: deactivate
echo.
