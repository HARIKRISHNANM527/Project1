import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import classification_report, confusion_matrix
import xgboost as xgb
import joblib
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).parent.parent))
from config import Config

def generate_sample_data(n_samples=5000):
    """Generate synthetic insurance claims data"""
    np.random.seed(Config.RANDOM_STATE)
    
    # Insurance types
    insurance_types = ['auto', 'health', 'life', 'home', 'travel', 'business', 'disability', 'liability']
    
    data = {
        'claim_id': [f'CLM{str(i).zfill(6)}' for i in range(n_samples)],
        'insurance_type': np.random.choice(insurance_types, n_samples),
        'customer_age': np.random.randint(18, 80, n_samples),
        'claim_amount': np.random.lognormal(9, 1.5, n_samples),
        'previous_claims': np.random.poisson(1.5, n_samples),
        'policy_age': np.random.randint(1, 120, n_samples),
        'days_since_policy': np.random.randint(30, 3650, n_samples),
        'accident_type': np.random.choice(['collision', 'theft', 'fire', 'natural_disaster', 'vandalism', 
                                          'medical', 'hospitalization', 'death', 'disability', 'property_damage'], n_samples),
        'location': np.random.choice(['urban', 'suburban', 'rural', 'highway'], n_samples),
        'hospital_name': np.random.choice([f'Hospital_{i}' for i in range(1, 21)], n_samples)
    }
    
    df = pd.DataFrame(data)
    
    # Generate fraud labels based on patterns
    fraud_probability = (
        (df['claim_amount'] > 50000).astype(int) * 0.3 +
        (df['previous_claims'] >= 3).astype(int) * 0.25 +
        (df['policy_age'] < 6).astype(int) * 0.2 +
        (df['customer_age'] < 25).astype(int) * 0.15 +
        (df['customer_age'] > 70).astype(int) * 0.1 +
        (df['insurance_type'].isin(['life', 'disability'])).astype(int) * 0.1 +
        np.random.random(n_samples) * 0.2
    )
    
    df['is_fraud'] = (fraud_probability > 0.6).astype(int)
    
    return df

def train_model():
    """Train fraud detection model"""
    print("Generating training data...")
    df = generate_sample_data(5000)
    
    # Save dataset
    Config.init_app()
    df.to_csv(Config.DATASET_PATH, index=False)
    print(f"Dataset saved to {Config.DATASET_PATH}")
    
    # Prepare features
    print("\nPreparing features...")
    X = df.drop(['claim_id', 'is_fraud'], axis=1)
    y = df['is_fraud']
    
    # Encode categorical features
    encoders = {}
    categorical_features = ['accident_type', 'location', 'hospital_name', 'insurance_type']
    
    for col in categorical_features:
        encoders[col] = LabelEncoder()
        X[col] = encoders[col].fit_transform(X[col])
    
    # Feature engineering
    X['claim_to_policy_ratio'] = X['claim_amount'] / (X['policy_age'] + 1)
    X['claims_frequency'] = X['previous_claims'] / (X['policy_age'] + 1)
    
    # Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=Config.TEST_SIZE, random_state=Config.RANDOM_STATE, stratify=y
    )
    
    print(f"Training set: {len(X_train)} samples")
    print(f"Test set: {len(X_test)} samples")
    print(f"Fraud rate: {y.mean():.2%}")
    
    # Train XGBoost model
    print("\nTraining XGBoost model...")
    model = xgb.XGBClassifier(
        n_estimators=200,
        max_depth=6,
        learning_rate=0.1,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=Config.RANDOM_STATE,
        eval_metric='logloss'
    )
    
    model.fit(X_train, y_train)
    
    # Evaluate
    print("\nEvaluating model...")
    y_pred = model.predict(X_test)
    
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=['Genuine', 'Fraud']))
    
    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))
    
    # Save model and preprocessors
    print("\nSaving model...")
    joblib.dump(model, Config.TRAINED_MODEL_PATH)
    joblib.dump(scaler, Config.SCALER_PATH)
    joblib.dump(encoders, Config.ENCODER_PATH)
    
    print(f"\nModel saved to {Config.TRAINED_MODEL_PATH}")
    print(f"Scaler saved to {Config.SCALER_PATH}")
    print(f"Encoders saved to {Config.ENCODER_PATH}")
    
    print("\n✓ Training complete!")

if __name__ == '__main__':
    train_model()
