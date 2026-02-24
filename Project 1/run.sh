#!/bin/bash

echo "========================================"
echo "ClaimWatch AI - Quick Start"
echo "========================================"
echo ""

echo "[1/4] Checking Python installation..."
python3 --version
if [ $? -ne 0 ]; then
    echo "ERROR: Python not found. Please install Python 3.8+"
    exit 1
fi
echo ""

echo "[2/4] Installing dependencies..."
pip3 install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo ""

echo "[3/4] Training model..."
python3 scripts/train_model.py
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to train model"
    exit 1
fi
echo ""

echo "[4/4] Starting application..."
echo ""
echo "========================================"
echo "Application running at http://localhost:5000"
echo "Press Ctrl+C to stop"
echo "========================================"
echo ""
python3 app.py
