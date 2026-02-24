# ClaimWatch AI – Insurance Fraud Detection Platform

An intelligent AI-powered system for detecting fraudulent insurance claims using machine learning, risk scoring, and explainable AI.

## Features

- **Fraud Classification**: XGBoost-powered prediction with 95%+ accuracy
- **Risk Scoring**: 0-100 fraud probability with Low/Medium/High categorization
- **Pattern Analysis**: Detect duplicate claims, suspicious locations, and fraud rings
- **Explainable AI**: SHAP values for transparent decision-making
- **Modern Dashboard**: Real-time analytics and visualization
- **RESTful API**: Flask backend with comprehensive endpoints

## Tech Stack

- **Backend**: Flask, Python 3.8+
- **ML**: XGBoost, Scikit-learn, SHAP
- **Frontend**: HTML5, CSS3, JavaScript, Chart.js
- **Database**: SQLite
- **Visualization**: NetworkX (fraud rings), Plotly

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Train the model
python scripts/train_model.py

# Run the application
python app.py

# Access at http://localhost:5000
```

## Project Structure

```
claimwatch-ai/
├── app.py                 # Flask application
├── config.py              # Configuration
├── requirements.txt       # Dependencies
├── models/               # Trained ML models
├── data/                 # Datasets
├── src/
│   ├── ml/              # ML modules
│   ├── api/             # API routes
│   └── utils/           # Utilities
├── static/              # CSS, JS, images
├── templates/           # HTML templates
└── scripts/             # Training scripts
```

## API Endpoints

- `POST /api/predict` - Predict fraud for single claim
- `POST /api/batch-predict` - Batch prediction
- `GET /api/analytics` - Get fraud analytics
- `GET /api/model-performance` - Model metrics

## License

MIT License
