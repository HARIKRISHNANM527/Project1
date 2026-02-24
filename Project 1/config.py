import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent

# Application settings
class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = True
    
    # Database
    DATABASE_PATH = BASE_DIR / 'data' / 'claims.db'
    
    # Model paths
    MODEL_DIR = BASE_DIR / 'models'
    TRAINED_MODEL_PATH = MODEL_DIR / 'fraud_detector.pkl'
    SCALER_PATH = MODEL_DIR / 'scaler.pkl'
    ENCODER_PATH = MODEL_DIR / 'encoder.pkl'
    
    # Data paths
    DATA_DIR = BASE_DIR / 'data'
    DATASET_PATH = DATA_DIR / 'insurance_claims.csv'
    
    # Risk thresholds
    LOW_RISK_THRESHOLD = 30
    MEDIUM_RISK_THRESHOLD = 70
    
    # Model parameters
    RANDOM_STATE = 42
    TEST_SIZE = 0.2
    
    @staticmethod
    def init_app():
        """Initialize application directories"""
        Config.MODEL_DIR.mkdir(exist_ok=True)
        Config.DATA_DIR.mkdir(exist_ok=True)
