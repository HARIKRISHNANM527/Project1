@echo off
echo ========================================
echo ClaimWatch AI - Quick Start
echo ========================================
echo.

echo [1/4] Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python not found. Please install Python 3.8+
    pause
    exit /b 1
)
echo.

echo [2/4] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo.

echo [3/4] Training model...
python scripts/train_model.py
if errorlevel 1 (
    echo ERROR: Failed to train model
    pause
    exit /b 1
)
echo.

echo [4/4] Starting application...
echo.
echo ========================================
echo Application running at http://localhost:5000
echo Press Ctrl+C to stop
echo ========================================
echo.
python app.py
