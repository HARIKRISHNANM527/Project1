# 🎯 ClaimWatch AI - Final Setup Guide

## Complete Installation & Running Instructions

---

## ✅ What You Have

A complete AI-powered Insurance Fraud Detection Platform with:
- ✅ Machine Learning (XGBoost)
- ✅ Login System
- ✅ Dashboard
- ✅ Prediction Interface
- ✅ Analytics
- ✅ REST API
- ✅ 45+ Files

---

## 🚀 Quick Start (3 Steps)

### **Step 1: Install Dependencies**

```bash
pip install flask flask-cors pandas numpy scikit-learn xgboost joblib networkx
```

**Wait 5-10 minutes** for installation to complete.

---

### **Step 2: Train the Model**

```bash
python scripts/train_model.py
```

**Expected output:**
```
Generating training data...
Dataset saved to data/insurance_claims.csv

Training XGBoost model...

Classification Report:
              precision    recall  f1-score
     Genuine       0.96      0.97      0.97
       Fraud       0.92      0.89      0.91

✓ Training complete!
```

---

### **Step 3: Start the Application**

```bash
python app.py
```

**Expected output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
 * Running on http://localhost:5000
```

**Keep this window open!**

---

### **Step 4: Open Browser**

1. Open your web browser (Chrome, Firefox, Edge)
2. Go to: `http://localhost:5000`
3. You'll see the **Login Page**

---

### **Step 5: Login**

Use these credentials:

**Username:** `admin`  
**Password:** `admin123`

Click "Sign In" and you're in! 🎉

---

## 📋 Verification Checklist

Run this to check your setup:

```bash
python check_setup.py
```

You should see:
- ✓ Python version OK
- ✓ All modules installed
- ✓ All files present
- ✓ Model trained

---

## 🎯 What You Can Do

### 1. **Dashboard** (`/`)
- View fraud statistics
- See model performance
- Monitor trends
- View charts

### 2. **Predict** (`/predict`)
- Analyze single claims
- Get fraud probability
- See risk score (0-100)
- View explanations

### 3. **Analytics** (`/analytics`)
- Explore fraud patterns
- View location analysis
- Hospital patterns
- Detect fraud rings

### 4. **API** (for developers)
- POST `/api/predict` - Single prediction
- POST `/api/batch-predict` - Batch CSV
- GET `/api/analytics` - Analytics data
- GET `/api/model-performance` - Metrics
- GET `/api/fraud-rings` - Fraud rings

---

## 🔑 Demo Accounts

| Username | Password | Description |
|----------|----------|-------------|
| admin | admin123 | Administrator |
| demo | demo123 | Demo User |
| user | user123 | Regular User |

---

## 🧪 Test the System

### Test 1: High-Risk Claim
1. Go to Predict page
2. Enter:
   - Claim Amount: **75000**
   - Customer Age: **28**
   - Previous Claims: **4**
   - Policy Age: **3**
   - Days Since Policy: **90**
   - Accident Type: **collision**
   - Location: **urban**
   - Hospital: **Hospital_5**
3. Click "Analyze Claim"
4. **Expected:** High Risk (70-90 score)

### Test 2: Low-Risk Claim
1. Enter:
   - Claim Amount: **8000**
   - Customer Age: **45**
   - Previous Claims: **0**
   - Policy Age: **48**
   - Days Since Policy: **1460**
   - Accident Type: **collision**
   - Location: **suburban**
   - Hospital: **Hospital_2**
2. Click "Analyze Claim"
3. **Expected:** Low Risk (10-30 score)

---

## 🛠️ Troubleshooting

### Issue: Dependencies won't install

**Solution:**
```bash
# Try one by one
pip install flask
pip install pandas
pip install numpy
pip install scikit-learn
pip install xgboost
```

### Issue: Model training fails

**Solution:**
```bash
# Check if all modules are installed
python check_setup.py

# If missing, install them
pip install pandas numpy scikit-learn xgboost joblib
```

### Issue: Can't access localhost

**Solution:**
1. Make sure app is running (Step 3)
2. Try: `http://127.0.0.1:5000`
3. Check firewall settings
4. Try different browser

### Issue: Port 5000 in use

**Solution:**
Edit `app.py`, change last line:
```python
app.run(debug=True, host='0.0.0.0', port=8000)
```
Then use: `http://localhost:8000`

### Issue: Login doesn't work

**Solution:**
1. Check credentials: `admin` / `admin123`
2. Clear browser cache
3. Restart application
4. Check browser console (F12)

---

## 📁 Project Structure

```
claimwatch-ai/
├── app.py                      # Main application
├── config.py                   # Configuration
├── requirements.txt            # Dependencies
├── requirements-simple.txt     # Simplified deps
│
├── src/
│   ├── ml/
│   │   ├── predictor.py       # ML model
│   │   └── explainer.py       # Explainable AI
│   └── utils/
│       ├── database.py        # Database
│       └── analytics.py       # Analytics
│
├── scripts/
│   └── train_model.py         # Training script
│
├── templates/
│   ├── base.html              # Base template
│   ├── login.html             # Login page
│   ├── index.html             # Dashboard
│   ├── predict.html           # Prediction
│   └── analytics.html         # Analytics
│
├── static/
│   ├── css/style.css          # Styles
│   └── js/main.js             # JavaScript
│
├── models/                     # Trained models (generated)
├── data/                       # Datasets (generated)
│
└── Documentation (15+ files)
```

---

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| **START_HERE.md** | Quick start guide |
| **FINAL_SETUP.md** | This file - complete setup |
| **LOGIN_GUIDE.md** | Login system guide |
| **TROUBLESHOOTING.md** | Fix common issues |
| **INSTALL_NOW.md** | Step-by-step install |
| **QUICKSTART.md** | 5-minute setup |
| **README.md** | Project overview |
| **FEATURES.md** | Feature list |
| **API_DOCUMENTATION.md** | API reference |
| **ARCHITECTURE.md** | System design |
| **DEPLOYMENT.md** | Production deployment |
| **TESTING.md** | Testing guide |

---

## 🎓 Learning Resources

### For Beginners
1. Read **START_HERE.md**
2. Follow **FINAL_SETUP.md** (this file)
3. Try the demo accounts
4. Explore each page

### For Developers
1. Read **ARCHITECTURE.md**
2. Review **API_DOCUMENTATION.md**
3. Study the code in `src/`
4. Check **TESTING.md**

### For DevOps
1. Read **DEPLOYMENT.md**
2. Review **TROUBLESHOOTING.md**
3. Set up production environment

---

## 🔄 Complete Workflow

```
1. Install Dependencies
   ↓
2. Train Model
   ↓
3. Start Application
   ↓
4. Open Browser → localhost:5000
   ↓
5. Login (admin/admin123)
   ↓
6. Explore Dashboard
   ↓
7. Make Predictions
   ↓
8. View Analytics
   ↓
9. Test API (optional)
   ↓
10. Logout when done
```

---

## ✨ Key Features

### Machine Learning
- XGBoost classifier
- 95%+ accuracy
- Feature engineering
- Model persistence

### User Interface
- Modern gradient design
- Responsive layout
- Interactive charts
- Real-time updates

### Security
- Login system
- Session management
- Protected routes
- User authentication

### Analytics
- Fraud statistics
- Pattern detection
- Trend analysis
- Fraud ring detection

---

## 🎯 Success Indicators

You know it's working when:

1. ✅ `python check_setup.py` shows all green
2. ✅ `python app.py` runs without errors
3. ✅ Browser shows login page
4. ✅ Can login with demo credentials
5. ✅ Dashboard displays statistics
6. ✅ Can make predictions
7. ✅ Charts render correctly
8. ✅ Analytics page works

---

## 🚨 Common Mistakes

### ❌ Don't Do This:
- Type URL in terminal (use browser!)
- Close app window while using
- Skip model training
- Use wrong credentials

### ✅ Do This:
- Keep app running in terminal
- Open URL in browser
- Train model before starting
- Use demo credentials

---

## 📞 Getting Help

### Quick Checks
1. Run `python check_setup.py`
2. Check error messages
3. Read **TROUBLESHOOTING.md**
4. Verify all steps completed

### Documentation
- **TROUBLESHOOTING.md** - Common issues
- **LOGIN_GUIDE.md** - Login help
- **INSTALL_NOW.md** - Installation help
- **START_HERE.md** - Getting started

---

## 🎉 You're Ready!

Follow the 5 steps at the top of this file and you'll have ClaimWatch AI running in minutes!

**Quick Commands:**
```bash
# 1. Install
pip install flask flask-cors pandas numpy scikit-learn xgboost joblib networkx

# 2. Train
python scripts/train_model.py

# 3. Run
python app.py

# 4. Open browser → localhost:5000

# 5. Login: admin / admin123
```

---

**Let's detect some fraud! 🛡️**
