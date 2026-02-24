import sqlite3
import json
from datetime import datetime
from pathlib import Path
from config import Config

class Database:
    def __init__(self):
        self.db_path = Config.DATABASE_PATH
        self.init_database()
    
    def init_database(self):
        """Initialize database tables"""
        self.db_path.parent.mkdir(exist_ok=True)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Claims table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS claims (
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
        ''')
        
        # Fraud patterns table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS fraud_patterns (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                pattern_type TEXT,
                pattern_data TEXT,
                detected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_claim(self, claim_data, prediction_result):
        """Save claim and prediction to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT OR REPLACE INTO claims 
                (claim_id, customer_age, claim_amount, previous_claims, policy_age,
                 accident_type, location, hospital_name, is_fraud, fraud_probability,
                 risk_score, risk_level)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                claim_data.get('claim_id', f"CLM{datetime.now().strftime('%Y%m%d%H%M%S')}"),
                claim_data.get('customer_age'),
                claim_data.get('claim_amount'),
                claim_data.get('previous_claims'),
                claim_data.get('policy_age'),
                claim_data.get('accident_type'),
                claim_data.get('location'),
                claim_data.get('hospital_name'),
                1 if prediction_result['is_fraud'] else 0,
                prediction_result['fraud_probability'],
                prediction_result['risk_score'],
                prediction_result['risk_level']
            ))
            
            conn.commit()
        except Exception as e:
            print(f"Error saving claim: {e}")
        finally:
            conn.close()
    
    def get_all_claims(self):
        """Retrieve all claims"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM claims ORDER BY created_at DESC')
        claims = cursor.fetchall()
        
        conn.close()
        return claims
    
    def get_fraud_statistics(self):
        """Get fraud statistics"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT 
                COUNT(*) as total_claims,
                SUM(CASE WHEN is_fraud = 1 THEN 1 ELSE 0 END) as fraud_claims,
                AVG(fraud_probability) as avg_fraud_prob,
                SUM(claim_amount) as total_amount,
                SUM(CASE WHEN is_fraud = 1 THEN claim_amount ELSE 0 END) as fraud_amount
            FROM claims
        ''')
        
        stats = cursor.fetchone()
        conn.close()
        
        return {
            'total_claims': stats[0] or 0,
            'fraud_claims': stats[1] or 0,
            'genuine_claims': (stats[0] or 0) - (stats[1] or 0),
            'avg_fraud_probability': stats[2] or 0,
            'total_amount': stats[3] or 0,
            'fraud_amount': stats[4] or 0
        }
