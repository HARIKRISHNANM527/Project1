#!/bin/bash

clear
echo "========================================"
echo "ClaimWatch AI - Simple Startup"
echo "========================================"
echo ""

echo "Step 1: Checking Python..."
python3 --version
if [ $? -ne 0 ]; then
    echo "ERROR: Python not found!"
    echo "Please install Python 3.8+ from python.org"
    exit 1
fi
echo "Python OK!"
echo ""

echo "Step 2: Installing dependencies (this may take 5-10 minutes)..."
echo "Please wait..."
pip3 install flask pandas numpy scikit-learn xgboost joblib
if [ $? -ne 0 ]; then
    echo "ERROR: Installation failed"
    exit 1
fi
echo "Dependencies installed!"
echo ""

echo "Step 3: Training model..."
python3 scripts/train_model.py
if [ $? -ne 0 ]; then
    echo "ERROR: Model training failed"
    exit 1
fi
echo "Model trained!"
echo ""

echo "Step 4: Starting application..."
echo ""
echo "========================================"
echo "Open your browser and go to:"
echo "http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop the server"
echo "========================================"
echo ""
python3 app.py
