@echo off
REM MediCheck Quick Start Script for Windows
REM This script sets up and runs the MediCheck app

echo.
echo ========================================
echo   MediCheck - Healthcare AI App
echo   Quick Start for Windows
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo [1/4] Python found ✓
echo.

REM Create virtual environment if it doesn't exist
if not exist venv (
    echo [2/4] Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo Virtual environment created ✓
) else (
    echo [2/4] Virtual environment already exists ✓
)

echo.

REM Activate virtual environment
echo [3/4] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)
echo Virtual environment activated ✓

echo.

REM Install dependencies
echo [4/4] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed ✓

echo.
echo ========================================
echo   Setup Complete!
echo ========================================
echo.
echo Starting MediCheck application...
echo.
echo Your browser should open automatically.
echo If not, visit: http://localhost:8501
echo.
echo Press Ctrl+C in this window to stop the app
echo.

REM Run the app
streamlit run app.py

pause
