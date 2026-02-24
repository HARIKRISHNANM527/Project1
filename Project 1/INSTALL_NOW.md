# 🚀 Install ClaimWatch AI - Step by Step

## Current Status
✓ Python 3.13.12 installed  
✓ All code files present  
✗ Dependencies not installed  
✗ Model not trained  

---

## Follow These Steps Exactly

### Step 1: Install Dependencies (5-10 minutes)

Open your terminal/command prompt and run:

```bash
pip install -r requirements.txt
```

**What you'll see:**
- Downloading packages...
- Installing flask, pandas, numpy, scikit-learn, xgboost, etc.
- This will take 5-10 minutes - BE PATIENT!

**Wait until you see:**
```
Successfully installed flask-3.0.0 pandas-2.1.4 numpy-1.26.2 ...
```

---

### Step 2: Verify Installation

```bash
python check_setup.py
```

**You should see:**
```
✓ All modules installed
```

---

### Step 3: Train the Model (30 seconds)

```bash
python scripts/train_model.py
```

**You should see:**
```
Generating training data...
Training XGBoost model...
✓ Training complete!
```

---

### Step 4: Start the Application

```bash
python app.py
```

**You should see:**
```
 * Running on http://127.0.0.1:5000
 * Running on http://localhost:5000
```

**DO NOT CLOSE THIS WINDOW!** Keep it running.

---

### Step 5: Open Your Browser

Open a NEW browser window and go to:

**http://localhost:5000**

OR

**http://127.0.0.1:5000**

You should see the ClaimWatch AI dashboard!

---

## If Step 1 Fails

### Error: "pip is not recognized"

**Solution:**
```bash
python -m pip install -r requirements.txt
```

### Error: "Permission denied"

**Solution (Windows):**
```bash
pip install --user -r requirements.txt
```

**Solution (Linux/Mac):**
```bash
pip3 install --user -r requirements.txt
```

### Error: "Could not find a version"

**Solution:** Update pip first
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## If Installation is Too Slow

Install packages one by one:

```bash
pip install flask
pip install pandas
pip install numpy
pip install scikit-learn
pip install xgboost
pip install joblib
pip install networkx
pip install flask-cors
```

---

## Alternative: Use Simple Start Script

### Windows:
```bash
simple_start.bat
```

### Linux/Mac:
```bash
chmod +x simple_start.sh
./simple_start.sh
```

This will do everything automatically!

---

## Verification Checklist

After each step, check:

- [ ] Step 1: Dependencies installed (no errors)
- [ ] Step 2: All modules show ✓ in check_setup.py
- [ ] Step 3: Model files created in models/ folder
- [ ] Step 4: Application shows "Running on http://..."
- [ ] Step 5: Browser shows ClaimWatch AI dashboard

---

## Success Indicators

You know it's working when:

1. ✅ Terminal shows "Running on http://127.0.0.1:5000"
2. ✅ Browser loads without errors
3. ✅ You see the dashboard with statistics
4. ✅ Charts are visible

---

## Still Having Issues?

### Check the Error Message

Look carefully at what the error says:
- "Module not found" → Install dependencies (Step 1)
- "Model not found" → Train model (Step 3)
- "Port in use" → Change port or kill process
- "Connection refused" → App not running (Step 4)

### Get Detailed Help

See **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)** for complete solutions.

---

## Quick Commands Reference

```bash
# Check setup
python check_setup.py

# Install dependencies
pip install -r requirements.txt

# Train model
python scripts/train_model.py

# Run application
python app.py

# Access application
http://localhost:5000
```

---

## What to Do Right Now

1. **Open your terminal/command prompt**
2. **Navigate to the project folder**
3. **Run:** `pip install -r requirements.txt`
4. **Wait 5-10 minutes** (grab a coffee ☕)
5. **Continue with Step 2** above

---

**Let's get ClaimWatch AI running! Start with Step 1 now! 🚀**
