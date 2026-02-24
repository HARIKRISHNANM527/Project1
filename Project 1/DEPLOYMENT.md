# ClaimWatch AI - Deployment Guide

## Prerequisites

- Python 3.8 or higher
- pip package manager
- 4GB RAM minimum
- Modern web browser

## Installation Steps

### 1. Clone or Download the Project

```bash
cd claimwatch-ai
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Train the Model

```bash
python scripts/train_model.py
```

This will:
- Generate synthetic training data (5000 samples)
- Train XGBoost model
- Save model artifacts to `models/` directory
- Display performance metrics

Expected output:
```
Training set: 4000 samples
Test set: 1000 samples
Fraud rate: 25.00%

Classification Report:
              precision    recall  f1-score   support
     Genuine       0.96      0.97      0.97       750
       Fraud       0.92      0.89      0.91       250

✓ Training complete!
```

### 5. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

### 6. Access the Dashboard

Open your browser and navigate to:
- Dashboard: http://localhost:5000
- Prediction: http://localhost:5000/predict
- Analytics: http://localhost:5000/analytics

## API Endpoints

### Predict Single Claim
```bash
POST /api/predict
Content-Type: application/json

{
  "claim_amount": 45000,
  "customer_age": 35,
  "previous_claims": 2,
  "policy_age": 24,
  "days_since_policy": 730,
  "accident_type": "collision",
  "location": "urban",
  "hospital_name": "Hospital_5"
}
```

### Batch Prediction
```bash
POST /api/batch-predict
Content-Type: multipart/form-data

file: claims.csv
```

### Get Analytics
```bash
GET /api/analytics
```

### Model Performance
```bash
GET /api/model-performance
```

### Fraud Rings Detection
```bash
GET /api/fraud-rings
```

## Production Deployment

### Using Gunicorn (Linux/Mac)

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Using Waitress (Windows)

```bash
pip install waitress
waitress-serve --host=0.0.0.0 --port=5000 app:app
```

### Docker Deployment

Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
RUN python scripts/train_model.py

EXPOSE 5000
CMD ["python", "app.py"]
```

Build and run:
```bash
docker build -t claimwatch-ai .
docker run -p 5000:5000 claimwatch-ai
```

## Environment Variables

Create `.env` file:
```
SECRET_KEY=your-secret-key-here
DEBUG=False
DATABASE_PATH=data/claims.db
```

## Troubleshooting

### Model Not Found Error
```bash
python scripts/train_model.py
```

### Port Already in Use
```bash
# Change port in app.py
app.run(debug=True, host='0.0.0.0', port=8000)
```

### Database Errors
```bash
# Delete and recreate database
rm data/claims.db
python app.py
```

## Performance Optimization

1. Enable caching for predictions
2. Use Redis for session management
3. Implement request rate limiting
4. Add database indexing
5. Use CDN for static assets

## Security Recommendations

1. Change SECRET_KEY in production
2. Enable HTTPS
3. Implement authentication
4. Add input validation
5. Use environment variables for sensitive data
6. Enable CORS only for trusted domains

## Monitoring

- Check logs: `tail -f app.log`
- Monitor CPU/Memory usage
- Track prediction latency
- Monitor fraud detection rate

## Support

For issues or questions, refer to the README.md or create an issue in the repository.
