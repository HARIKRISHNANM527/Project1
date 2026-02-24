# ClaimWatch AI - API Documentation

## Base URL
```
http://localhost:5000
```

## Authentication
Currently, no authentication is required. In production, implement JWT or OAuth2.

---

## Endpoints

### 1. Predict Single Claim

**Endpoint**: `POST /api/predict`

**Description**: Analyze a single insurance claim for fraud detection.

**Request Body**:
```json
{
  "claim_amount": 45000.00,
  "customer_age": 35,
  "previous_claims": 2,
  "policy_age": 24,
  "days_since_policy": 730,
  "accident_type": "collision",
  "location": "urban",
  "hospital_name": "Hospital_5"
}
```

**Response**:
```json
{
  "success": true,
  "prediction": {
    "is_fraud": true,
    "fraud_probability": 0.78,
    "risk_score": 78,
    "risk_level": "High"
  },
  "explanation": {
    "top_factors": [
      {
        "feature": "Claim Amount",
        "contribution": 0.35,
        "impact": "increases"
      },
      {
        "feature": "Previous Claims",
        "contribution": 0.30,
        "impact": "increases"
      }
    ],
    "summary": "This claim has a HIGH fraud risk (78%). Primary concern: Claim Amount. Recommend manual investigation."
  }
}
```

**Status Codes**:
- `200 OK`: Successful prediction
- `400 Bad Request`: Missing or invalid fields
- `500 Internal Server Error`: Server error

---

### 2. Batch Prediction

**Endpoint**: `POST /api/batch-predict`

**Description**: Process multiple claims from a CSV file.

**Request**: Multipart form data with CSV file

**CSV Format**:
```csv
claim_id,claim_amount,customer_age,previous_claims,policy_age,days_since_policy,accident_type,location,hospital_name
CLM001,45000,35,2,24,730,collision,urban,Hospital_5
CLM002,15000,42,0,36,1095,theft,suburban,Hospital_3
```

**Response**:
```json
{
  "success": true,
  "predictions": [
    {
      "claim_id": "CLM001",
      "is_fraud": true,
      "fraud_probability": 0.78,
      "risk_score": 78,
      "risk_level": "High"
    },
    {
      "claim_id": "CLM002",
      "is_fraud": false,
      "fraud_probability": 0.23,
      "risk_score": 23,
      "risk_level": "Low"
    }
  ],
  "summary": {
    "total": 2,
    "fraudulent": 1,
    "genuine": 1
  }
}
```

---

### 3. Get Analytics

**Endpoint**: `GET /api/analytics`

**Description**: Retrieve fraud analytics and patterns.

**Response**:
```json
{
  "success": true,
  "statistics": {
    "total_claims": 150,
    "fraud_claims": 38,
    "genuine_claims": 112,
    "avg_fraud_probability": 0.42,
    "total_amount": 4500000,
    "fraud_amount": 1200000
  },
  "trends": {
    "daily": [
      {
        "date": "2026-02-20",
        "fraud_count": 5,
        "total_count": 20
      }
    ],
    "fraud_rate": 0.25
  },
  "patterns": {
    "high_risk_locations": [
      {"location": "urban", "count": 15},
      {"location": "highway", "count": 8}
    ],
    "high_risk_hospitals": [
      {"hospital": "Hospital_5", "count": 12},
      {"hospital": "Hospital_3", "count": 9}
    ],
    "high_risk_accident_types": [
      {"type": "collision", "count": 18},
      {"type": "theft", "count": 10}
    ],
    "age_distribution": [
      {"age_group": "<25", "count": 8},
      {"age_group": "25-34", "count": 12}
    ],
    "amount_distribution": [
      {"amount_range": "25K-50K", "count": 15},
      {"amount_range": ">100K", "count": 5}
    ]
  }
}
```

---

### 4. Model Performance

**Endpoint**: `GET /api/model-performance`

**Description**: Get model performance metrics.

**Response**:
```json
{
  "success": true,
  "metrics": {
    "accuracy": 0.95,
    "precision": 0.92,
    "recall": 0.89,
    "f1_score": 0.91,
    "roc_auc": 0.96,
    "confusion_matrix": [
      [710, 40],
      [28, 222]
    ]
  }
}
```

---

### 5. Fraud Rings Detection

**Endpoint**: `GET /api/fraud-rings`

**Description**: Detect organized fraud rings using graph analysis.

**Response**:
```json
{
  "success": true,
  "fraud_rings": [
    {
      "ring_id": 1,
      "claims": ["CLM001", "CLM005", "CLM012"],
      "size": 3,
      "entities": [
        "claim_CLM001",
        "claim_CLM005",
        "claim_CLM012",
        "hospital_Hospital_5",
        "location_urban"
      ]
    }
  ]
}
```

---

## Error Responses

### 400 Bad Request
```json
{
  "error": "Missing field: claim_amount"
}
```

### 500 Internal Server Error
```json
{
  "error": "Model not loaded. Train the model first."
}
```

---

## Data Types

### Claim Object
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| claim_amount | float | Yes | Claim amount in dollars |
| customer_age | integer | Yes | Customer age (18-100) |
| previous_claims | integer | Yes | Number of previous claims |
| policy_age | integer | Yes | Policy age in months |
| days_since_policy | integer | Yes | Days since policy start |
| accident_type | string | Yes | Type of accident |
| location | string | Yes | Claim location |
| hospital_name | string | Yes | Hospital name |

### Accident Types
- `collision`
- `theft`
- `fire`
- `natural_disaster`
- `vandalism`

### Location Types
- `urban`
- `suburban`
- `rural`
- `highway`

### Risk Levels
- `Low`: 0-30
- `Medium`: 31-70
- `High`: 71-100

---

## Rate Limiting
Currently no rate limiting. Recommended for production:
- 100 requests per minute per IP
- 1000 requests per hour per IP

---

## Examples

### cURL Example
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

### Python Example
```python
import requests

url = "http://localhost:5000/api/predict"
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

response = requests.post(url, json=data)
result = response.json()
print(result)
```

### JavaScript Example
```javascript
fetch('http://localhost:5000/api/predict', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    claim_amount: 45000,
    customer_age: 35,
    previous_claims: 2,
    policy_age: 24,
    days_since_policy: 730,
    accident_type: 'collision',
    location: 'urban',
    hospital_name: 'Hospital_5'
  })
})
.then(response => response.json())
.then(data => console.log(data));
```

---

## Versioning
Current version: v1.0.0

Future versions will use URL versioning:
- `/api/v1/predict`
- `/api/v2/predict`

---

## Support
For API issues or questions, refer to the main README.md or DEPLOYMENT.md documentation.
