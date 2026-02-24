import pandas as pd
import numpy as np
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).parent.parent))
from config import Config

def generate_test_claims(n_samples=100):
    """Generate sample claims for testing"""
    np.random.seed(42)
    
    data = {
        'claim_id': [f'TEST{str(i).zfill(4)}' for i in range(n_samples)],
        'customer_age': np.random.randint(20, 75, n_samples),
        'claim_amount': np.random.lognormal(9, 1.2, n_samples),
        'previous_claims': np.random.poisson(1, n_samples),
        'policy_age': np.random.randint(6, 60, n_samples),
        'days_since_policy': np.random.randint(180, 2000, n_samples),
        'accident_type': np.random.choice(['collision', 'theft', 'fire', 'natural_disaster'], n_samples),
        'location': np.random.choice(['urban', 'suburban', 'rural'], n_samples),
        'hospital_name': np.random.choice([f'Hospital_{i}' for i in range(1, 11)], n_samples)
    }
    
    df = pd.DataFrame(data)
    
    # Save
    output_path = Config.DATA_DIR / 'test_claims.csv'
    df.to_csv(output_path, index=False)
    print(f"Generated {n_samples} test claims")
    print(f"Saved to: {output_path}")
    
    return df

if __name__ == '__main__':
    generate_test_claims()
