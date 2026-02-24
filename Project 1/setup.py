from setuptools import setup, find_packages

setup(
    name='claimwatch-ai',
    version='1.0.0',
    description='AI-powered Insurance Fraud Detection Platform',
    author='ClaimWatch Team',
    packages=find_packages(),
    install_requires=[
        'flask>=3.0.0',
        'flask-cors>=4.0.0',
        'pandas>=2.1.4',
        'numpy>=1.26.2',
        'scikit-learn>=1.3.2',
        'xgboost>=2.0.3',
        'shap>=0.44.0',
        'matplotlib>=3.8.2',
        'seaborn>=0.13.0',
        'plotly>=5.18.0',
        'networkx>=3.2.1',
        'python-dotenv>=1.0.0',
        'joblib>=1.3.2',
    ],
    python_requires='>=3.8',
)
