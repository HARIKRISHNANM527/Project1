from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_cors import CORS
import pandas as pd
import numpy as np
from pathlib import Path
import joblib
import json
from functools import wraps

from config import Config
from src.ml.predictor import FraudPredictor
from src.ml.explainer import FraudExplainer
from src.utils.database import Database
from src.utils.analytics import Analytics
from src.utils.auth import UserAuth

app = Flask(__name__)
app.config.from_object(Config)
app.secret_key = Config.SECRET_KEY
CORS(app)

# Initialize components
Config.init_app()
predictor = FraudPredictor()
explainer = FraudExplainer()
db = Database()
analytics = Analytics()
auth = UserAuth()

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'logged_in' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/login')
def login():
    """Login page"""
    if 'logged_in' in session:
        return redirect(url_for('index'))
    return render_template('login.html')

@app.route('/api/login', methods=['POST'])
def api_login():
    """Handle login"""
    try:
        data = request.json
        username = data.get('username')
        password = data.get('password')
        
        # Authenticate using database
        result = auth.authenticate_user(username, password)
        
        if result['success']:
            session['logged_in'] = True
            session['username'] = result['user']['username']
            session['user_id'] = result['user']['id']
            session['full_name'] = result['user']['full_name']
            session['role'] = result['user']['role']
            return jsonify({'success': True, 'message': 'Login successful'})
        else:
            return jsonify({'success': False, 'message': result['message']}), 401
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/logout')
def logout():
    """Logout"""
    session.clear()
    return redirect(url_for('login'))

@app.route('/register')
def register():
    """Registration page"""
    if 'logged_in' in session:
        return redirect(url_for('index'))
    return render_template('register.html')

@app.route('/api/register', methods=['POST'])
def api_register():
    """Handle user registration"""
    try:
        data = request.json
        username = data.get('username', '').strip()
        email = data.get('email', '').strip()
        password = data.get('password', '')
        confirm_password = data.get('confirm_password', '')
        full_name = data.get('full_name', '').strip()
        
        # Validation
        if not username or not email or not password:
            return jsonify({'success': False, 'message': 'All fields are required'}), 400
        
        if len(username) < 3:
            return jsonify({'success': False, 'message': 'Username must be at least 3 characters'}), 400
        
        if len(password) < 8:
            return jsonify({'success': False, 'message': 'Password must be at least 8 characters'}), 400
        
        if password != confirm_password:
            return jsonify({'success': False, 'message': 'Passwords do not match'}), 400
        
        # Email validation
        if '@' not in email or '.' not in email:
            return jsonify({'success': False, 'message': 'Invalid email address'}), 400
        
        # Password strength validation
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        
        if not (has_upper and has_lower and has_digit):
            return jsonify({
                'success': False, 
                'message': 'Password must contain uppercase, lowercase, and number'
            }), 400
        
        # Register user
        result = auth.register_user(username, email, password, full_name)
        
        if result['success']:
            return jsonify({'success': True, 'message': 'Registration successful! Please login.'})
        else:
            return jsonify({'success': False, 'message': result['message']}), 400
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/')
@login_required
def index():
    """Main dashboard"""
    return render_template('index.html', username=session.get('username'))

@app.route('/predict')
@login_required
def predict_page():
    """Prediction page"""
    return render_template('predict.html', username=session.get('username'))

@app.route('/analytics')
@login_required
def analytics_page():
    """Analytics dashboard"""
    return render_template('analytics.html', username=session.get('username'))

@app.route('/api/predict', methods=['POST'])
def predict():
    """Predict fraud for a single claim"""
    try:
        data = request.json
        
        # Validate input
        required_fields = ['claim_amount', 'customer_age', 'previous_claims', 
                          'policy_age', 'accident_type', 'location', 'insurance_type']
        
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing field: {field}'}), 400
        
        # Make prediction
        result = predictor.predict_single(data)
        
        # Get explanation
        explanation = explainer.explain_prediction(data, result)
        
        # Save to database
        db.save_claim(data, result)
        
        return jsonify({
            'success': True,
            'prediction': result,
            'explanation': explanation
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/batch-predict', methods=['POST'])
def batch_predict():
    """Batch prediction from CSV"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        df = pd.read_csv(file)
        
        results = predictor.predict_batch(df)
        
        return jsonify({
            'success': True,
            'predictions': results.to_dict('records'),
            'summary': {
                'total': len(results),
                'fraudulent': int(results['is_fraud'].sum()),
                'genuine': int((~results['is_fraud']).sum())
            }
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/analytics', methods=['GET'])
def get_analytics():
    """Get fraud analytics"""
    try:
        stats = analytics.get_fraud_statistics()
        trends = analytics.get_fraud_trends()
        patterns = analytics.get_pattern_analysis()
        
        return jsonify({
            'success': True,
            'statistics': stats,
            'trends': trends,
            'patterns': patterns
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/model-performance', methods=['GET'])
def model_performance():
    """Get model performance metrics"""
    try:
        metrics = predictor.get_performance_metrics()
        return jsonify({
            'success': True,
            'metrics': metrics
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/fraud-rings', methods=['GET'])
def fraud_rings():
    """Detect fraud rings using graph analysis"""
    try:
        rings = analytics.detect_fraud_rings()
        return jsonify({
            'success': True,
            'fraud_rings': rings
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
