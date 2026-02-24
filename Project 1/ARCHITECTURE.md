# ClaimWatch AI - System Architecture

## Overview

ClaimWatch AI is a multi-layered fraud detection framework designed for insurance claim analysis using machine learning, pattern recognition, and explainable AI.

## Architecture Layers

### 1. Detection Brain (Core AI Models)

#### A. Claim Scoring Model
- **Algorithm**: XGBoost Classifier
- **Input Features**:
  - Structured data: claim_amount, customer_age, previous_claims, policy_age
  - Categorical: accident_type, location, hospital_name
  - Engineered: claim_to_policy_ratio, claims_frequency
- **Output**:
  - Binary classification (fraud/genuine)
  - Fraud probability (0-1)
  - Risk score (0-100)
  - Risk level (Low/Medium/High)

#### B. Graph-Based Fraud Ring Detection
- **Concept**: Network analysis to detect organized fraud
- **Implementation**: NetworkX graph analysis
- **Nodes**: Claims, Hospitals, Locations
- **Edges**: Shared attributes between entities
- **Detection**: Connected components analysis
- **Output**: Fraud rings with 2+ connected claims

#### C. Pattern Analysis Engine
- **Behavioral Intelligence**:
  - Frequent claims in short periods
  - Repeated claim locations
  - High claim-to-policy ratios
  - Same repair workshop recurring
- **Clustering**: Location, hospital, accident type patterns
- **Anomaly Detection**: Statistical outliers in claim amounts

### 2. Risk Scoring Engine

```
Risk Score = Fraud Probability × 100

Risk Levels:
- Low Risk: 0-30
- Medium Risk: 31-70
- High Risk: 71-100
```

### 3. Explainable AI Layer

- **Method**: Feature importance analysis
- **Output**: Top contributing factors
- **Format**: Human-readable explanations
- **Purpose**: Regulatory compliance and transparency

## Technology Stack

### Backend
- **Framework**: Flask 3.0
- **ML Library**: XGBoost 2.0, Scikit-learn 1.3
- **Data Processing**: Pandas, NumPy
- **Graph Analysis**: NetworkX
- **Explainability**: SHAP (conceptual)

### Frontend
- **HTML5/CSS3**: Modern responsive design
- **JavaScript**: Vanilla JS for interactions
- **Charts**: Chart.js for visualizations
- **Design**: Gradient UI with glassmorphism

### Database
- **Type**: SQLite
- **Tables**:
  - claims: Claim records and predictions
  - fraud_patterns: Detected patterns

### Model Persistence
- **Format**: Joblib/Pickle
- **Artifacts**:
  - fraud_detector.pkl (trained model)
  - scaler.pkl (StandardScaler)
  - encoder.pkl (LabelEncoders)

## Data Flow

```
User Input → Preprocessing → Feature Engineering → Model Prediction
                                                          ↓
                                                    Risk Scoring
                                                          ↓
                                                    Explainability
                                                          ↓
                                                    Database Storage
                                                          ↓
                                                    Dashboard Display
```

## API Architecture

### RESTful Endpoints

1. **POST /api/predict**
   - Single claim prediction
   - Returns: prediction + explanation

2. **POST /api/batch-predict**
   - CSV upload for batch processing
   - Returns: predictions for all claims

3. **GET /api/analytics**
   - Fraud statistics and trends
   - Pattern analysis results

4. **GET /api/model-performance**
   - Model metrics (accuracy, precision, recall, F1, ROC-AUC)
   - Confusion matrix

5. **GET /api/fraud-rings**
   - Detected fraud rings
   - Graph analysis results

## Model Training Pipeline

```
Data Generation → Feature Engineering → Train/Test Split
                                              ↓
                                        Model Training
                                              ↓
                                        Evaluation
                                              ↓
                                        Model Persistence
```

### Training Features
- Numerical: claim_amount, customer_age, previous_claims, policy_age
- Categorical: accident_type, location, hospital_name
- Engineered: claim_to_policy_ratio, claims_frequency

### Model Parameters
```python
XGBClassifier(
    n_estimators=200,
    max_depth=6,
    learning_rate=0.1,
    subsample=0.8,
    colsample_bytree=0.8
)
```

## Performance Metrics

- **Accuracy**: Overall correctness
- **Precision**: Fraud prediction accuracy
- **Recall**: Fraud detection rate (critical)
- **F1-Score**: Harmonic mean
- **ROC-AUC**: Model discrimination ability

## Scalability Considerations

### Current MVP
- Single-server deployment
- SQLite database
- Synchronous processing

### Production Scaling
- Load balancer (Nginx)
- Multiple Flask workers (Gunicorn)
- PostgreSQL/MySQL database
- Redis caching
- Async processing (Celery)
- Model serving (TensorFlow Serving)

## Security Features

- Input validation
- SQL injection prevention (parameterized queries)
- CORS configuration
- Secret key management
- Environment variable configuration

## Future Enhancements

1. **Deep Learning**: CNN for document fraud detection
2. **Real-time Processing**: Streaming analytics
3. **Advanced Graphs**: PyTorch Geometric for complex networks
4. **Time Series**: Temporal pattern analysis
5. **Ensemble Models**: Multiple model voting
6. **AutoML**: Automated hyperparameter tuning
7. **A/B Testing**: Model comparison framework

## Monitoring & Logging

- Application logs
- Prediction logs
- Performance metrics
- Error tracking
- Fraud detection rate monitoring

## Compliance

- GDPR considerations
- Data privacy
- Audit trails
- Explainable decisions
- Bias detection and mitigation
