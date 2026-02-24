@echo off
cls
echo ========================================
echo ClaimWatch AI - Simple Startup
echo ========================================
echo.

echo Step 1: Checking Python...
python --version
if errorlevel 1 (
    echo ERROR: Python not found!
    echo Please install Python 3.8+ from python.org
    pause
    exit /b 1
)
echo Python OK!
echo.

echo Step 2: Installing dependencies (this may take 5-10 minutes)...
echo Please wait...
pip install flask pandas numpy scikit-learn xgboost joblib
if errorlevel 1 (
    echo ERROR: Installation failed
    pause
    exit /b 1
)
echo Dependencies installed!
echo.

echo Step 3: Training model...
python scripts/train_model.py
if errorlevel 1 (
    echo ERROR: Model training failed
    pause
    exit /b 1
)
echo Model trained!
echo.

echo Step 4: Starting application...
echo.
echo ========================================
echo Open your browser and go to:
echo http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.
python app.py
