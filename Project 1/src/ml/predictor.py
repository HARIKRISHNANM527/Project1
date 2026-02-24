import pandas as pd
import numpy as np
import joblib
from pathlib import Path
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix
import xgboost as xgb

from config import Config

class FraudPredictor:
    def __init__(self):
        self.model = None
        self.scaler = None
        self.encoders = {}
        self.feature_names = []
        self.load_model()
    
    def load_model(self):
        """Load trained model and preprocessors"""
        try:
            if Config.TRAINED_MODEL_PATH.exists():
                self.model = joblib.load(Config.TRAINED_MODEL_PATH)
                self.scaler = joblib.load(Config.SCALER_PATH)
                self.encoders = joblib.load(Config.ENCODER_PATH)
                print("Model loaded successfully")
        except Exception as e:
            print(f"Model not found: {e}")
    
    def preprocess_data(self, data, is_training=False):
        """Preprocess input data"""
        df = pd.DataFrame([data]) if isinstance(data, dict) else data.copy()
        
        # Categorical features
        categorical_features = ['accident_type', 'location', 'hospital_name', 'insurance_type']
        
        # Encode categorical features
        for col in categorical_features:
            if col in df.columns:
                if is_training:
                    self.encoders[col] = LabelEncoder()
                    df[col] = self.encoders[col].fit_transform(df[col].astype(str))
                else:
                    if col in self.encoders:
                        df[col] = df[col].astype(str).apply(
                            lambda x: self.encoders[col].transform([x])[0] 
                            if x in self.encoders[col].classes_ else -1
                        )
                    else:
                        # If encoder doesn't exist, use default encoding
                        df[col] = 0
        
        # Numerical features
        numerical_features = ['claim_amount', 'customer_age', 'previous_claims', 
                            'policy_age', 'days_since_policy']
        
        # Feature engineering
        if 'claim_amount' in df.columns and 'policy_age' in df.columns:
            df['claim_to_policy_ratio'] = df['claim_amount'] / (df['policy_age'] + 1)
        
        if 'previous_claims' in df.columns and 'policy_age' in df.columns:
            df['claims_frequency'] = df['previous_claims'] / (df['policy_age'] + 1)
        
        # Select features
        feature_cols = numerical_features + categorical_features + ['claim_to_policy_ratio', 'claims_frequency']
        feature_cols = [col for col in feature_cols if col in df.columns]
        
        X = df[feature_cols]
        
        # Scale features
        if is_training:
            self.scaler = StandardScaler()
            X_scaled = self.scaler.fit_transform(X)
        else:
            X_scaled = self.scaler.transform(X)
        
        self.feature_names = feature_cols
        return X_scaled, feature_cols
    
    def predict_single(self, claim_data):
        """Predict fraud for a single claim"""
        if self.model is None:
            raise Exception("Model not loaded. Train the model first.")
        
        X, _ = self.preprocess_data(claim_data, is_training=False)
        
        # Get prediction probability
        fraud_prob = self.model.predict_proba(X)[0][1]
        is_fraud = fraud_prob > 0.5
        
        # Calculate risk score
        risk_score = int(fraud_prob * 100)
        
        # Determine risk level
        if risk_score < Config.LOW_RISK_THRESHOLD:
            risk_level = "Low"
        elif risk_score < Config.MEDIUM_RISK_THRESHOLD:
            risk_level = "Medium"
        else:
            risk_level = "High"
        
        return {
            'is_fraud': bool(is_fraud),
            'fraud_probability': float(fraud_prob),
            'risk_score': risk_score,
            'risk_level': risk_level
        }
    
    def predict_batch(self, df):
        """Predict fraud for multiple claims"""
        X, _ = self.preprocess_data(df, is_training=False)
        
        predictions = self.model.predict(X)
        probabilities = self.model.predict_proba(X)[:, 1]
        
        results = df.copy()
        results['is_fraud'] = predictions
        results['fraud_probability'] = probabilities
        results['risk_score'] = (probabilities * 100).astype(int)
        results['risk_level'] = results['risk_score'].apply(self._get_risk_level)
        
        return results
    
    def _get_risk_level(self, score):
        """Get risk level from score"""
        if score < Config.LOW_RISK_THRESHOLD:
            return "Low"
        elif score < Config.MEDIUM_RISK_THRESHOLD:
            return "Medium"
        return "High"
    
    def get_performance_metrics(self):
        """Get model performance metrics"""
        if not Config.DATASET_PATH.exists():
            return None
        
        # Load test data
        df = pd.read_csv(Config.DATASET_PATH)
        X, _ = self.preprocess_data(df.drop('is_fraud', axis=1), is_training=False)
        y = df['is_fraud']
        
        # Predictions
        y_pred = self.model.predict(X)
        y_prob = self.model.predict_proba(X)[:, 1]
        
        # Calculate metrics
        cm = confusion_matrix(y, y_pred)
        
        return {
            'accuracy': float(accuracy_score(y, y_pred)),
            'precision': float(precision_score(y, y_pred)),
            'recall': float(recall_score(y, y_pred)),
            'f1_score': float(f1_score(y, y_pred)),
            'roc_auc': float(roc_auc_score(y, y_prob)),
            'confusion_matrix': cm.tolist()
        }
