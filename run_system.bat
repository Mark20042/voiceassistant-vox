@echo off
title VOX System Launcher
echo ===================================================
echo           INITIALIZING VOX SYSTEM V2.0
echo ===================================================

REM Activate Virtual Environment if exists
if exist "venv\Scripts\activate.bat" (
    echo Activating Virtual Environment...
    call venv\Scripts\activate.bat
)

echo.
echo [1/3] Checking Backend Dependencies...
cd backend
pip install -r requirements.txt
if %ERRORLEVEL% NEQ 0 (
    echo Error installing dependencies. Please check Python setup.
    pause
    exit
)

echo.
echo [2/3] Starting Backend Server...
start "VOX Neural Engine (Backend)" cmd /k "uvicorn main:app --reload --host 0.0.0.0 --port 8000"

echo.
echo [3/3] Starting Frontend Interface...
cd ../frontend
if not exist "node_modules" (
    echo Node modules not found. Installing...
    call npm install
)
start "VOX Visual Interface (Frontend)" cmd /k "npm run dev"

echo.
echo ===================================================
echo           SYSTEM STARTUP SEQUENCE COMPLETE
echo ===================================================
echo.
echo The interface should open in your browser shortly.
echo If not, navigate to: http://localhost:5173
echo.
pause
