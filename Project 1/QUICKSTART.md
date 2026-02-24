# ClaimWatch AI - Quick Start Guide

Get up and running in 5 minutes!

## Prerequisites Check

```bash
# Check Python version (need 3.8+)
python --version

# Check pip
pip --version
```

## Installation (3 Steps)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Train the Model
```bash
python scripts/train_model.py
```

You should see:
```
Generating training data...
Dataset saved to data/insurance_claims.csv

Preparing features...
Training set: 4000 samples
Test set: 1000 samples
Fraud rate: 25.00%

Training XGBoost model...

Evaluating model...

Classification Report:
              precision    recall  f1-score   support
     Genuine       0.96      0.97      0.97       750
       Fraud       0.92      0.89      0.91       250

✓ Training complete!
```

### Step 3: Run the Application
```bash
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
```

## Access the Application

Open your browser and visit:

1. **Dashboard**: http://localhost:5000
   - View fraud statistics
   - See model performance
   - Monitor trends

2. **Predict**: http://localhost:5000/predict
   - Analyze single claims
   - Get instant fraud predictions
   - View risk scores

3. **Analytics**: http://localhost:5000/analytics
   - Explore fraud patterns
   - Detect fraud rings
   - View detailed charts

## Quick Test

### Test a High-Risk Claim

1. Go to http://localhost:5000/predict
2. Enter these values:
   - Claim Amount: **75000**
   - Customer Age: **28**
   - Previous Claims: **4**
   - Policy Age: **3**
   - Days Since Policy: **90**
   - Accident Type: **collision**
   - Location: **urban**
   - Hospital Name: **Hospital_5**
3. Click "Analyze Claim"

**Expected Result**: High Risk (70-90 score), Fraudulent prediction

### Test a Low-Risk Claim

1. Enter these values:
   - Claim Amount: **8000**
   - Customer Age: **45**
   - Previous Claims: **0**
   - Policy Age: **48**
   - Days Since Policy: **1460**
   - Accident Type: **collision**
   - Location: **suburban**
   - Hospital Name: **Hospital_2**
2. Click "Analyze Claim"

**Expected Result**: Low Risk (10-30 score), Genuine prediction

## Using the API

### Test with cURL
```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "claim_amount": 45000,
    "customer_age": 35,
    "previous_claims": 2,
    "policy_age": 24,
    "days_since_policy": 730,
    "accident_type": "collision",
    "location": "urban",
    "hospital_name": "Hospital_5"
  }'
```

### Test with Python
```python
import requests

response = requests.post('http://localhost:5000/api/predict', json={
    "claim_amount": 45000,
    "customer_age": 35,
    "previous_claims": 2,
    "policy_age": 24,
    "days_since_policy": 730,
    "accident_type": "collision",
    "location": "urban",
    "hospital_name": "Hospital_5"
})

print(response.json())
```

## One-Command Setup (Windows)

```bash
run.bat
```

## One-Command Setup (Linux/Mac)

```bash
chmod +x run.sh
./run.sh
```

## Troubleshooting

### "Model not found" error
```bash
python scripts/train_model.py
```

### Port 5000 already in use
Edit `app.py` and change:
```python
app.run(debug=True, host='0.0.0.0', port=8000)
```

### Module not found
```bash
pip install -r requirements.txt
```

### Permission denied (Linux/Mac)
```bash
chmod +x run.sh
```

## Next Steps

1. **Read the Documentation**
   - [README.md](README.md) - Project overview
   - [FEATURES.md](FEATURES.md) - Feature list
   - [API_DOCUMENTATION.md](API_DOCUMENTATION.md) - API reference

2. **Explore the Code**
   - `src/ml/predictor.py` - ML model
   - `src/utils/analytics.py` - Analytics engine
   - `templates/` - Frontend pages

3. **Customize**
   - Adjust risk thresholds in `config.py`
   - Add new features to the model
   - Customize the UI in `static/css/style.css`

4. **Deploy**
   - See [DEPLOYMENT.md](DEPLOYMENT.md) for production setup
   - Configure environment variables
   - Set up monitoring

## Key Features to Try

✅ Single claim prediction with explainable AI  
✅ Batch CSV upload for multiple claims  
✅ Real-time fraud statistics dashboard  
✅ Pattern analysis (locations, hospitals, age groups)  
✅ Fraud ring detection using graph analysis  
✅ Model performance metrics  
✅ Risk scoring (Low/Medium/High)  

## Support

- Check [TESTING.md](TESTING.md) for testing guide
- Review [ARCHITECTURE.md](ARCHITECTURE.md) for system design
- See [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) for code organization

## Success Indicators

You're all set if you can:
- ✅ Access the dashboard at http://localhost:5000
- ✅ Make a prediction and see results
- ✅ View analytics charts
- ✅ Get API responses

**Congratulations! ClaimWatch AI is ready to detect fraud! 🛡️**
