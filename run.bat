@echo off
REM Hospital Management System - Startup Script for Windows

echo ====================================
echo Hospital Management System
echo ====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.7+ from python.org
    pause
    exit /b 1
)

echo [✓] Python found
echo.

REM Navigate to project directory
cd "%~dp0"

REM Check if requirements are installed
pip show Flask >nul 2>&1
if errorlevel 1 (
    echo [!] Dependencies not installed
    echo Installing packages...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo Error: Failed to install packages
        pause
        exit /b 1
    )
    echo [✓] Packages installed successfully
) else (
    echo [✓] All dependencies are installed
)

echo.
echo Starting Flask application...
echo.
echo ====================================
echo Web Application is running!
echo Open your browser and go to:
echo → http://localhost:5000
echo ====================================
echo.
echo Press CTRL+C to stop the server
echo.

python app.py

pause
