# ClaimWatch AI - Troubleshooting Guide

## Issue: Can't Open Localhost

### Step 1: Check Python Installation

```bash
python --version
```

You should see Python 3.8 or higher. If not, install Python from python.org.

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: This may take 5-10 minutes. Wait for it to complete.

### Step 3: Train the Model

```bash
python scripts/train_model.py
```

You should see:
```
Generating training data...
Training XGBoost model...
✓ Training complete!
```

### Step 4: Run the Application

```bash
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
 * Running on http://localhost:5000
```

### Step 5: Open Browser

Open your web browser and go to:
- http://localhost:5000
- OR http://127.0.0.1:5000

---

## Common Issues & Solutions

### Issue 1: "Module not found" Error

**Solution**: Install dependencies
```bash
pip install -r requirements.txt
```

### Issue 2: "Model not found" Error

**Solution**: Train the model first
```bash
python scripts/train_model.py
```

### Issue 3: Port 5000 Already in Use

**Solution A**: Kill the process using port 5000
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID_NUMBER> /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9
```

**Solution B**: Change the port in app.py
Edit the last line of `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=8000)
```
Then access: http://localhost:8000

### Issue 4: "Permission Denied" (Linux/Mac)

**Solution**: Use sudo or virtual environment
```bash
# Option 1: Use virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt

# Option 2: Use --user flag
pip install --user -r requirements.txt
```

### Issue 5: Application Starts but Browser Shows Error

**Possible Causes**:
1. Model not trained
2. Database not initialized
3. Wrong URL

**Solution**:
```bash
# 1. Train model
python scripts/train_model.py

# 2. Delete old database (if exists)
rm data/claims.db  # Linux/Mac
del data\claims.db  # Windows

# 3. Restart application
python app.py

# 4. Try both URLs
http://localhost:5000
http://127.0.0.1:5000
```

### Issue 6: Slow Installation

**Cause**: Large packages (pandas, xgboost) take time to download

**Solution**: Be patient, it can take 5-10 minutes depending on your internet speed.

### Issue 7: "No module named 'flask'"

**Solution**: Flask not installed
```bash
pip install flask
# Or install all dependencies
pip install -r requirements.txt
```

---

## Step-by-Step Verification

Run these commands one by one:

### 1. Check Python
```bash
python --version
```
Expected: Python 3.8.x or higher

### 2. Check pip
```bash
pip --version
```
Expected: pip version number

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```
Expected: All packages installed successfully

### 4. Verify Installation
```bash
python -c "import flask; print('Flask OK')"
python -c "import pandas; print('Pandas OK')"
python -c "import xgboost; print('XGBoost OK')"
```
Expected: All print "OK"

### 5. Train Model
```bash
python scripts/train_model.py
```
Expected: "✓ Training complete!"

### 6. Check Model Files
```bash
# Windows
dir models

# Linux/Mac
ls -la models/
```
Expected: fraud_detector.pkl, scaler.pkl, encoder.pkl

### 7. Run Application
```bash
python app.py
```
Expected: "Running on http://127.0.0.1:5000"

### 8. Test in Browser
Open: http://localhost:5000

---

## Quick Fix Script

Create a file `fix.bat` (Windows) or `fix.sh` (Linux/Mac):

**fix.bat** (Windows):
```batch
@echo off
echo Installing dependencies...
pip install -r requirements.txt
echo.
echo Training model...
python scripts/train_model.py
echo.
echo Starting application...
python app.py
```

**fix.sh** (Linux/Mac):
```bash
#!/bin/bash
echo "Installing dependencies..."
pip install -r requirements.txt
echo ""
echo "Training model..."
python scripts/train_model.py
echo ""
echo "Starting application..."
python app.py
```

Run it:
```bash
# Windows
fix.bat

# Linux/Mac
chmod +x fix.sh
./fix.sh
```

---

## Still Not Working?

### Check Firewall
Make sure your firewall allows Python to use port 5000.

### Check Antivirus
Some antivirus software blocks local servers. Temporarily disable it.

### Use Different Browser
Try Chrome, Firefox, or Edge.

### Check Console Output
Look for error messages when running `python app.py`

### Verify File Structure
Make sure all files are in the correct locations:
```
claimwatch-ai/
├── app.py
├── config.py
├── requirements.txt
├── src/
├── templates/
├── static/
└── scripts/
```

---

## Getting Detailed Error Information

If you see an error, run with verbose output:

```bash
python -v app.py
```

Or check Python path:
```bash
python -c "import sys; print(sys.path)"
```

---

## Alternative: Use Virtual Environment

This is the recommended approach:

```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate it
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Train model
python scripts/train_model.py

# 5. Run app
python app.py
```

---

## Test API Without Browser

If browser doesn't work, test the API directly:

```bash
# Test if server is running
curl http://localhost:5000

# Or use Python
python -c "import requests; print(requests.get('http://localhost:5000').status_code)"
```

---

## Contact Information

If none of these solutions work:
1. Check the error message carefully
2. Review the console output
3. Verify all files are present
4. Make sure Python 3.8+ is installed

---

## Success Indicators

You know it's working when:
- ✅ No error messages in console
- ✅ Console shows "Running on http://127.0.0.1:5000"
- ✅ Browser loads the dashboard
- ✅ You can see statistics and charts

---

## Next Steps After Success

Once it's working:
1. Try making a prediction
2. Upload a CSV file
3. View analytics
4. Test the API endpoints

Good luck! 🚀
