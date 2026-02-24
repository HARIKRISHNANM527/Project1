import pandas as pd
import numpy as np
from collections import defaultdict
import networkx as nx
from config import Config
from src.utils.database import Database

class Analytics:
    def __init__(self):
        self.db = Database()
    
    def get_fraud_statistics(self):
        """Get comprehensive fraud statistics"""
        return self.db.get_fraud_statistics()
    
    def get_fraud_trends(self):
        """Analyze fraud trends over time"""
        claims = self.db.get_all_claims()
        
        if not claims:
            return {'daily': [], 'weekly': [], 'monthly': []}
        
        df = pd.DataFrame(claims, columns=[
            'id', 'claim_id', 'customer_age', 'claim_amount', 'previous_claims',
            'policy_age', 'accident_type', 'location', 'hospital_name',
            'is_fraud', 'fraud_probability', 'risk_score', 'risk_level', 'created_at'
        ])
        
        df['created_at'] = pd.to_datetime(df['created_at'])
        df['date'] = df['created_at'].dt.date
        
        # Daily trends
        daily = df.groupby('date').agg({
            'is_fraud': 'sum',
            'claim_id': 'count'
        }).reset_index()
        
        daily_trends = [
            {'date': str(row['date']), 'fraud_count': int(row['is_fraud']), 'total_count': int(row['claim_id'])}
            for _, row in daily.iterrows()
        ]
        
        return {
            'daily': daily_trends[-30:],  # Last 30 days
            'fraud_rate': float(df['is_fraud'].mean()) if len(df) > 0 else 0
        }
    
    def get_pattern_analysis(self):
        """Analyze fraud patterns"""
        claims = self.db.get_all_claims()
        
        if not claims:
            return {}
        
        df = pd.DataFrame(claims, columns=[
            'id', 'claim_id', 'customer_age', 'claim_amount', 'previous_claims',
            'policy_age', 'accident_type', 'location', 'hospital_name',
            'is_fraud', 'fraud_probability', 'risk_score', 'risk_level', 'created_at'
        ])
        
        fraud_df = df[df['is_fraud'] == 1]
        
        patterns = {
            'high_risk_locations': self._get_top_locations(fraud_df),
            'high_risk_hospitals': self._get_top_hospitals(fraud_df),
            'high_risk_accident_types': self._get_top_accident_types(fraud_df),
            'age_distribution': self._get_age_distribution(fraud_df),
            'amount_distribution': self._get_amount_distribution(fraud_df)
        }
        
        return patterns
    
    def _get_top_locations(self, df):
        """Get top fraud locations"""
        if df.empty:
            return []
        
        location_counts = df['location'].value_counts().head(5)
        return [
            {'location': loc, 'count': int(count)}
            for loc, count in location_counts.items()
        ]
    
    def _get_top_hospitals(self, df):
        """Get top fraud hospitals"""
        if df.empty:
            return []
        
        hospital_counts = df['hospital_name'].value_counts().head(5)
        return [
            {'hospital': hosp, 'count': int(count)}
            for hosp, count in hospital_counts.items()
        ]
    
    def _get_top_accident_types(self, df):
        """Get top fraud accident types"""
        if df.empty:
            return []
        
        accident_counts = df['accident_type'].value_counts().head(5)
        return [
            {'type': acc_type, 'count': int(count)}
            for acc_type, count in accident_counts.items()
        ]
    
    def _get_age_distribution(self, df):
        """Get age distribution of fraudulent claims"""
        if df.empty:
            return []
        
        bins = [0, 25, 35, 45, 55, 65, 100]
        labels = ['<25', '25-34', '35-44', '45-54', '55-64', '65+']
        
        df['age_group'] = pd.cut(df['customer_age'], bins=bins, labels=labels)
        age_dist = df['age_group'].value_counts().sort_index()
        
        return [
            {'age_group': str(age), 'count': int(count)}
            for age, count in age_dist.items()
        ]
    
    def _get_amount_distribution(self, df):
        """Get claim amount distribution"""
        if df.empty:
            return []
        
        bins = [0, 10000, 25000, 50000, 100000, float('inf')]
        labels = ['<10K', '10K-25K', '25K-50K', '50K-100K', '>100K']
        
        df['amount_group'] = pd.cut(df['claim_amount'], bins=bins, labels=labels)
        amount_dist = df['amount_group'].value_counts().sort_index()
        
        return [
            {'amount_range': str(amt), 'count': int(count)}
            for amt, count in amount_dist.items()
        ]
    
    def detect_fraud_rings(self):
        """Detect fraud rings using graph analysis"""
        claims = self.db.get_all_claims()
        
        if not claims:
            return []
        
        df = pd.DataFrame(claims, columns=[
            'id', 'claim_id', 'customer_age', 'claim_amount', 'previous_claims',
            'policy_age', 'accident_type', 'location', 'hospital_name',
            'is_fraud', 'fraud_probability', 'risk_score', 'risk_level', 'created_at'
        ])
        
        fraud_df = df[df['is_fraud'] == 1]
        
        # Build graph
        G = nx.Graph()
        
        # Add nodes and edges based on shared attributes
        for _, claim in fraud_df.iterrows():
            claim_node = f"claim_{claim['claim_id']}"
            hospital_node = f"hospital_{claim['hospital_name']}"
            location_node = f"location_{claim['location']}"
            
            G.add_edge(claim_node, hospital_node)
            G.add_edge(claim_node, location_node)
        
        # Find connected components (potential fraud rings)
        fraud_rings = []
        for component in nx.connected_components(G):
            if len(component) >= 3:  # At least 3 connected entities
                claims_in_ring = [node.replace('claim_', '') for node in component if node.startswith('claim_')]
                if len(claims_in_ring) >= 2:
                    fraud_rings.append({
                        'ring_id': len(fraud_rings) + 1,
                        'claims': claims_in_ring,
                        'size': len(claims_in_ring),
                        'entities': list(component)
                    })
        
        return fraud_rings[:10]  # Top 10 rings
