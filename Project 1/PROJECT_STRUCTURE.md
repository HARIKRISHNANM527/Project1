# ClaimWatch AI - Project Structure

```
claimwatch-ai/
│
├── app.py                          # Main Flask application
├── config.py                       # Configuration settings
├── requirements.txt                # Python dependencies
├── setup.py                        # Package setup file
├── .gitignore                      # Git ignore rules
│
├── README.md                       # Project overview
├── ARCHITECTURE.md                 # System architecture documentation
├── DEPLOYMENT.md                   # Deployment instructions
├── FEATURES.md                     # Feature documentation
├── API_DOCUMENTATION.md            # API reference
├── TESTING.md                      # Testing guide
├── PROJECT_STRUCTURE.md            # This file
│
├── run.sh                          # Quick start script (Linux/Mac)
├── run.bat                         # Quick start script (Windows)
│
├── src/                            # Source code directory
│   ├── __init__.py
│   │
│   ├── ml/                         # Machine Learning modules
│   │   ├── __init__.py
│   │   ├── predictor.py           # Fraud prediction model
│   │   └── explainer.py           # Explainable AI module
│   │
│   └── utils/                      # Utility modules
│       ├── __init__.py
│       ├── database.py            # Database operations
│       └── analytics.py           # Analytics and pattern detection
│
├── scripts/                        # Utility scripts
│   ├── __init__.py
│   ├── train_model.py             # Model training script
│   └── generate_sample_claims.py  # Test data generator
│
├── templates/                      # HTML templates
│   ├── base.html                  # Base template
│   ├── index.html                 # Dashboard page
│   ├── predict.html               # Prediction page
│   └── analytics.html             # Analytics page
│
├── static/                         # Static files
│   ├── css/
│   │   └── style.css              # Main stylesheet
│   │
│   └── js/
│       └── main.js                # JavaScript utilities
│
├── models/                         # Trained ML models
│   ├── .gitkeep
│   ├── fraud_detector.pkl         # Trained XGBoost model (generated)
│   ├── scaler.pkl                 # Feature scaler (generated)
│   └── encoder.pkl                # Label encoders (generated)
│
└── data/                           # Data directory
    ├── .gitkeep
    ├── insurance_claims.csv       # Training dataset (generated)
    ├── test_claims.csv            # Test dataset (generated)
    └── claims.db                  # SQLite database (generated)
```

## Directory Descriptions

### Root Directory
- **app.py**: Main Flask application with route definitions and API endpoints
- **config.py**: Configuration class with paths, thresholds, and settings
- **requirements.txt**: All Python package dependencies
- **setup.py**: Package installation configuration

### src/ml/
Machine learning components:
- **predictor.py**: 
  - FraudPredictor class
  - Model loading and prediction
  - Preprocessing pipeline
  - Risk scoring logic
  
- **explainer.py**:
  - FraudExplainer class
  - Feature importance calculation
  - Human-readable explanations
  - Summary generation

### src/utils/
Utility modules:
- **database.py**:
  - Database class
  - SQLite operations
  - Claim storage
  - Statistics queries
  
- **analytics.py**:
  - Analytics class
  - Pattern detection
  - Trend analysis
  - Fraud ring detection using NetworkX

### scripts/
Utility scripts:
- **train_model.py**: 
  - Generate synthetic training data
  - Train XGBoost model
  - Evaluate performance
  - Save model artifacts
  
- **generate_sample_claims.py**:
  - Generate test claim data
  - CSV export

### templates/
HTML templates using Jinja2:
- **base.html**: Base layout with navbar and footer
- **index.html**: Dashboard with statistics and charts
- **predict.html**: Claim prediction form and results
- **analytics.html**: Advanced analytics and fraud rings

### static/
Frontend assets:
- **css/style.css**: 
  - Modern gradient design
  - Responsive layout
  - Component styles
  - Animations
  
- **js/main.js**:
  - Utility functions
  - API calls
  - Chart rendering
  - Form validation

### models/
Trained model artifacts (generated after training):
- **fraud_detector.pkl**: XGBoost classifier
- **scaler.pkl**: StandardScaler for feature normalization
- **encoder.pkl**: Dictionary of LabelEncoders for categorical features

### data/
Data storage (generated at runtime):
- **insurance_claims.csv**: Training dataset (5000 samples)
- **test_claims.csv**: Test dataset
- **claims.db**: SQLite database with claims and patterns tables

## File Sizes (Approximate)

```
app.py                    ~3 KB
config.py                 ~1 KB
requirements.txt          ~0.5 KB

src/ml/predictor.py       ~8 KB
src/ml/explainer.py       ~4 KB
src/utils/database.py     ~5 KB
src/utils/analytics.py    ~7 KB

scripts/train_model.py    ~5 KB

templates/base.html       ~1 KB
templates/index.html      ~3 KB
templates/predict.html    ~4 KB
templates/analytics.html  ~3 KB

static/css/style.css      ~8 KB
static/js/main.js         ~2 KB

models/fraud_detector.pkl ~500 KB (after training)
data/insurance_claims.csv ~500 KB (after generation)
data/claims.db            Variable (grows with usage)
```

## Key Components Flow

```
User Request
    ↓
app.py (Flask Routes)
    ↓
src/ml/predictor.py (Prediction)
    ↓
src/ml/explainer.py (Explanation)
    ↓
src/utils/database.py (Storage)
    ↓
Response to User
```

## Database Schema

### claims table
```sql
CREATE TABLE claims (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    claim_id TEXT UNIQUE,
    customer_age INTEGER,
    claim_amount REAL,
    previous_claims INTEGER,
    policy_age INTEGER,
    accident_type TEXT,
    location TEXT,
    hospital_name TEXT,
    is_fraud INTEGER,
    fraud_probability REAL,
    risk_score INTEGER,
    risk_level TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

### fraud_patterns table
```sql
CREATE TABLE fraud_patterns (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pattern_type TEXT,
    pattern_data TEXT,
    detected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

## Configuration Variables

Located in `config.py`:
- `SECRET_KEY`: Flask secret key
- `DATABASE_PATH`: SQLite database path
- `MODEL_DIR`: Directory for trained models
- `DATA_DIR`: Directory for datasets
- `LOW_RISK_THRESHOLD`: 30
- `MEDIUM_RISK_THRESHOLD`: 70
- `RANDOM_STATE`: 42
- `TEST_SIZE`: 0.2

## Environment Variables

Optional `.env` file:
```
SECRET_KEY=your-secret-key
DEBUG=True
DATABASE_PATH=data/claims.db
```

## Generated Files

After running `python scripts/train_model.py`:
- models/fraud_detector.pkl
- models/scaler.pkl
- models/encoder.pkl
- data/insurance_claims.csv

After running the application:
- data/claims.db

## Import Structure

```python
# Main application
from config import Config
from src.ml.predictor import FraudPredictor
from src.ml.explainer import FraudExplainer
from src.utils.database import Database
from src.utils.analytics import Analytics

# ML modules
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
import xgboost as xgb

# Data processing
import pandas as pd
import numpy as np

# Web framework
from flask import Flask, render_template, request, jsonify
```

## Extensibility Points

### Adding New Features
1. Create new module in `src/`
2. Import in `app.py`
3. Add route/endpoint
4. Update templates

### Adding New ML Models
1. Create new predictor in `src/ml/`
2. Train and save model
3. Update predictor.py to load new model
4. Add ensemble logic if needed

### Adding New Analytics
1. Add methods to `src/utils/analytics.py`
2. Create new API endpoint in `app.py`
3. Add visualization in templates

### Database Migration
1. Update schema in `src/utils/database.py`
2. Create migration script
3. Update queries

## Dependencies Graph

```
app.py
├── config.py
├── src/ml/predictor.py
│   └── config.py
├── src/ml/explainer.py
├── src/utils/database.py
│   └── config.py
└── src/utils/analytics.py
    └── src/utils/database.py

templates/*.html
└── static/css/style.css
└── static/js/main.js
```

## Build Process

1. Install dependencies: `pip install -r requirements.txt`
2. Train model: `python scripts/train_model.py`
3. Run application: `python app.py`
4. Access at: `http://localhost:5000`

## Deployment Structure

Production deployment adds:
- `gunicorn` or `waitress` WSGI server
- `nginx` reverse proxy
- SSL certificates
- Environment-specific configs
- Logging configuration
- Monitoring tools
