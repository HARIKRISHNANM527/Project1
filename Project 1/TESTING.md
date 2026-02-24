# ClaimWatch AI - Testing Guide

## Testing Strategy

### 1. Unit Tests
Test individual components in isolation.

### 2. Integration Tests
Test API endpoints and database interactions.

### 3. Model Tests
Validate ML model performance and predictions.

### 4. UI Tests
Test frontend functionality and user interactions.

---

## Manual Testing

### Test Case 1: Single Claim Prediction

**Objective**: Verify fraud prediction for a single claim

**Steps**:
1. Navigate to http://localhost:5000/predict
2. Fill in the form:
   - Claim Amount: 75000
   - Customer Age: 28
   - Previous Claims: 4
   - Policy Age: 3
   - Days Since Policy: 90
   - Accident Type: collision
   - Location: urban
   - Hospital Name: Hospital_5
3. Click "Analyze Claim"

**Expected Result**:
- Risk Score: 70-90 (High Risk)
- Prediction: Fraudulent
- Explanation shows top contributing factors

---

### Test Case 2: Genuine Claim

**Objective**: Verify genuine claim detection

**Steps**:
1. Navigate to http://localhost:5000/predict
2. Fill in the form:
   - Claim Amount: 8000
   - Customer Age: 45
   - Previous Claims: 0
   - Policy Age: 48
   - Days Since Policy: 1460
   - Accident Type: collision
   - Location: suburban
   - Hospital Name: Hospital_2
3. Click "Analyze Claim"

**Expected Result**:
- Risk Score: 10-30 (Low Risk)
- Prediction: Genuine
- Green success indicator

---

### Test Case 3: Batch Processing

**Objective**: Test CSV upload and batch prediction

**Steps**:
1. Create test CSV file with 10 claims
2. Navigate to prediction page
3. Upload CSV file
4. Review batch results

**Expected Result**:
- All claims processed
- Summary statistics displayed
- Individual predictions available

---

### Test Case 4: Analytics Dashboard

**Objective**: Verify analytics visualization

**Steps**:
1. Navigate to http://localhost:5000/analytics
2. Review all charts and statistics

**Expected Result**:
- Charts render correctly
- Data is accurate
- No console errors

---

### Test Case 5: Model Performance

**Objective**: Check model metrics

**Steps**:
1. Navigate to http://localhost:5000
2. View performance chart

**Expected Result**:
- Accuracy > 90%
- Recall > 85%
- All metrics displayed

---

## API Testing

### Using cURL

#### Test Prediction Endpoint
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

#### Test Analytics Endpoint
```bash
curl http://localhost:5000/api/analytics
```

#### Test Model Performance
```bash
curl http://localhost:5000/api/model-performance
```

---

## Automated Testing

### Create test_api.py
```python
import unittest
import json
from app import app

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True
    
    def test_predict_endpoint(self):
        data = {
            "claim_amount": 45000,
            "customer_age": 35,
            "previous_claims": 2,
            "policy_age": 24,
            "days_since_policy": 730,
            "accident_type": "collision",
            "location": "urban",
            "hospital_name": "Hospital_5"
        }
        
        response = self.app.post('/api/predict',
                                data=json.dumps(data),
                                content_type='application/json')
        
        self.assertEqual(response.status_code, 200)
        result = json.loads(response.data)
        self.assertTrue(result['success'])
        self.assertIn('prediction', result)
    
    def test_analytics_endpoint(self):
        response = self.app.get('/api/analytics')
        self.assertEqual(response.status_code, 200)
        result = json.loads(response.data)
        self.assertTrue(result['success'])
    
    def test_model_performance(self):
        response = self.app.get('/api/model-performance')
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
```

### Run Tests
```bash
python -m unittest test_api.py
```

---

## Performance Testing

### Load Testing with Apache Bench
```bash
# Install Apache Bench
# Ubuntu: sudo apt-get install apache2-utils
# Mac: brew install httpd

# Test 1000 requests with 10 concurrent users
ab -n 1000 -c 10 http://localhost:5000/
```

### Expected Performance
- Response time: < 200ms
- Throughput: > 50 requests/second
- Error rate: < 1%

---

## Model Testing

### Test Model Accuracy
```python
from src.ml.predictor import FraudPredictor
import pandas as pd

predictor = FraudPredictor()

# Test data
test_claims = [
    {
        "claim_amount": 75000,
        "customer_age": 28,
        "previous_claims": 4,
        "policy_age": 3,
        "days_since_policy": 90,
        "accident_type": "collision",
        "location": "urban",
        "hospital_name": "Hospital_5"
    }
]

for claim in test_claims:
    result = predictor.predict_single(claim)
    print(f"Risk Score: {result['risk_score']}")
    print(f"Is Fraud: {result['is_fraud']}")
```

---

## Edge Cases

### Test Case: Missing Fields
```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"claim_amount": 45000}'
```
**Expected**: 400 Bad Request with error message

### Test Case: Invalid Data Types
```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "claim_amount": "invalid",
    "customer_age": 35
  }'
```
**Expected**: 400 Bad Request or 500 with validation error

### Test Case: Extreme Values
- Claim Amount: 0, negative, 1 billion
- Customer Age: 0, 150
- Previous Claims: -1, 1000

---

## Browser Testing

### Browsers to Test
- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile Safari (iOS)
- Chrome Mobile (Android)

### Responsive Testing
- Desktop: 1920x1080, 1366x768
- Tablet: 768x1024
- Mobile: 375x667, 414x896

---

## Security Testing

### SQL Injection Test
Try injecting SQL in form fields:
```
'; DROP TABLE claims; --
```
**Expected**: Input sanitized, no SQL execution

### XSS Test
Try injecting JavaScript:
```html
<script>alert('XSS')</script>
```
**Expected**: Input escaped, no script execution

---

## Regression Testing

After any code changes, run:
1. All unit tests
2. API endpoint tests
3. Model prediction tests
4. UI functionality tests
5. Performance benchmarks

---

## Test Data

### Sample CSV for Batch Testing
```csv
claim_id,claim_amount,customer_age,previous_claims,policy_age,days_since_policy,accident_type,location,hospital_name
TEST001,75000,28,4,3,90,collision,urban,Hospital_5
TEST002,8000,45,0,48,1460,collision,suburban,Hospital_2
TEST003,120000,72,5,2,60,fire,urban,Hospital_5
TEST004,15000,35,1,36,1095,theft,rural,Hospital_8
TEST005,45000,55,2,24,730,collision,highway,Hospital_3
```

---

## Continuous Integration

### GitHub Actions Example
```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.9
    - name: Install dependencies
      run: pip install -r requirements.txt
    - name: Train model
      run: python scripts/train_model.py
    - name: Run tests
      run: python -m unittest discover
```

---

## Test Coverage

Target coverage: > 80%

```bash
pip install coverage
coverage run -m unittest discover
coverage report
coverage html
```

---

## Troubleshooting Tests

### Model Not Found
```bash
python scripts/train_model.py
```

### Database Errors
```bash
rm data/claims.db
python app.py
```

### Port Conflicts
Change port in test configuration or kill existing process

---

## Test Checklist

- [ ] All API endpoints return 200 OK
- [ ] Fraud prediction works correctly
- [ ] Genuine claims detected properly
- [ ] Batch processing handles CSV files
- [ ] Analytics dashboard displays data
- [ ] Charts render without errors
- [ ] Form validation works
- [ ] Error messages are clear
- [ ] Mobile responsive design works
- [ ] No console errors
- [ ] Model metrics are accurate
- [ ] Database saves predictions
- [ ] Fraud rings detection works
- [ ] Performance meets benchmarks
- [ ] Security tests pass
