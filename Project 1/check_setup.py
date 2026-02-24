"""
ClaimWatch AI - Setup Checker
This script checks if everything is properly installed and configured.
"""

import sys
import os

def check_python_version():
    """Check Python version"""
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro} - Need 3.8+")
        return False

def check_module(module_name):
    """Check if a module is installed"""
    try:
        __import__(module_name)
        print(f"✓ {module_name} - Installed")
        return True
    except ImportError:
        print(f"✗ {module_name} - NOT installed")
        return False

def check_files():
    """Check if required files exist"""
    print("\nChecking files...")
    required_files = [
        'app.py',
        'config.py',
        'requirements.txt',
        'src/ml/predictor.py',
        'src/ml/explainer.py',
        'src/utils/database.py',
        'src/utils/analytics.py',
        'scripts/train_model.py',
        'templates/index.html',
        'templates/predict.html',
        'templates/analytics.html',
        'static/css/style.css',
        'static/js/main.js'
    ]
    
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file}")
        else:
            print(f"✗ {file} - MISSING")
            all_exist = False
    
    return all_exist

def check_model_files():
    """Check if model files exist"""
    print("\nChecking model files...")
    model_files = [
        'models/fraud_detector.pkl',
        'models/scaler.pkl',
        'models/encoder.pkl'
    ]
    
    all_exist = True
    for file in model_files:
        if os.path.exists(file):
            print(f"✓ {file}")
        else:
            print(f"✗ {file} - NOT TRAINED YET")
            all_exist = False
    
    return all_exist

def main():
    print("=" * 50)
    print("ClaimWatch AI - Setup Checker")
    print("=" * 50)
    print()
    
    # Check Python version
    python_ok = check_python_version()
    print()
    
    # Check required modules
    print("Checking required modules...")
    modules = [
        'flask',
        'pandas',
        'numpy',
        'sklearn',
        'xgboost',
        'joblib',
        'networkx'
    ]
    
    modules_ok = all(check_module(module) for module in modules)
    print()
    
    # Check files
    files_ok = check_files()
    print()
    
    # Check model files
    model_ok = check_model_files()
    print()
    
    # Summary
    print("=" * 50)
    print("SUMMARY")
    print("=" * 50)
    
    if python_ok:
        print("✓ Python version OK")
    else:
        print("✗ Python version too old - Install Python 3.8+")
    
    if modules_ok:
        print("✓ All modules installed")
    else:
        print("✗ Some modules missing - Run: pip install -r requirements.txt")
    
    if files_ok:
        print("✓ All files present")
    else:
        print("✗ Some files missing - Check project structure")
    
    if model_ok:
        print("✓ Model trained")
    else:
        print("✗ Model not trained - Run: python scripts/train_model.py")
    
    print()
    
    if python_ok and modules_ok and files_ok and model_ok:
        print("🎉 Everything is ready!")
        print("Run: python app.py")
        print("Then open: http://localhost:5000")
    else:
        print("⚠️  Setup incomplete. Follow the instructions above.")
        print()
        print("Quick fix:")
        print("1. pip install -r requirements.txt")
        print("2. python scripts/train_model.py")
        print("3. python app.py")
    
    print("=" * 50)

if __name__ == '__main__':
    main()
