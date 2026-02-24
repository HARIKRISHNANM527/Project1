import shap
import numpy as np
import pandas as pd

class FraudExplainer:
    def __init__(self):
        self.explainer = None
    
    def explain_prediction(self, claim_data, prediction_result):
        """Generate explanation for a prediction using feature importance"""
        
        # Feature importance mapping (simplified for MVP)
        feature_contributions = self._calculate_feature_importance(claim_data, prediction_result)
        
        # Sort by absolute contribution
        sorted_features = sorted(
            feature_contributions.items(), 
            key=lambda x: abs(x[1]), 
            reverse=True
        )[:5]
        
        explanation = {
            'top_factors': [
                {
                    'feature': self._format_feature_name(feat),
                    'contribution': float(contrib),
                    'impact': 'increases' if contrib > 0 else 'decreases'
                }
                for feat, contrib in sorted_features
            ],
            'summary': self._generate_summary(sorted_features, prediction_result)
        }
        
        return explanation
    
    def _calculate_feature_importance(self, claim_data, prediction_result):
        """Calculate feature importance (rule-based for MVP)"""
        contributions = {}
        fraud_prob = prediction_result['fraud_probability']
        
        # Claim amount impact
        claim_amount = claim_data.get('claim_amount', 0)
        if claim_amount > 50000:
            contributions['claim_amount'] = 0.35 * fraud_prob
        elif claim_amount > 20000:
            contributions['claim_amount'] = 0.20 * fraud_prob
        else:
            contributions['claim_amount'] = -0.10 * fraud_prob
        
        # Previous claims impact
        prev_claims = claim_data.get('previous_claims', 0)
        if prev_claims >= 3:
            contributions['previous_claims'] = 0.30 * fraud_prob
        elif prev_claims >= 1:
            contributions['previous_claims'] = 0.15 * fraud_prob
        else:
            contributions['previous_claims'] = -0.15 * fraud_prob
        
        # Policy age impact
        policy_age = claim_data.get('policy_age', 0)
        if policy_age < 6:
            contributions['policy_age'] = 0.25 * fraud_prob
        else:
            contributions['policy_age'] = -0.10 * fraud_prob
        
        # Customer age impact
        customer_age = claim_data.get('customer_age', 0)
        if customer_age < 25 or customer_age > 70:
            contributions['customer_age'] = 0.15 * fraud_prob
        else:
            contributions['customer_age'] = -0.05 * fraud_prob
        
        # Location impact
        location = claim_data.get('location', '')
        if location in ['high_risk_area_1', 'high_risk_area_2']:
            contributions['location'] = 0.20 * fraud_prob
        else:
            contributions['location'] = 0.05 * fraud_prob
        
        return contributions
    
    def _format_feature_name(self, feature):
        """Format feature name for display"""
        name_map = {
            'claim_amount': 'Claim Amount',
            'previous_claims': 'Previous Claims',
            'policy_age': 'Policy Age',
            'customer_age': 'Customer Age',
            'location': 'Location',
            'accident_type': 'Accident Type',
            'hospital_name': 'Hospital'
        }
        return name_map.get(feature, feature.replace('_', ' ').title())
    
    def _generate_summary(self, top_features, prediction_result):
        """Generate human-readable summary"""
        risk_level = prediction_result['risk_level']
        risk_score = prediction_result['risk_score']
        
        if risk_level == "High":
            summary = f"This claim has a HIGH fraud risk ({risk_score}%). "
        elif risk_level == "Medium":
            summary = f"This claim has a MEDIUM fraud risk ({risk_score}%). "
        else:
            summary = f"This claim has a LOW fraud risk ({risk_score}%). "
        
        if top_features:
            top_factor = self._format_feature_name(top_features[0][0])
            summary += f"Primary concern: {top_factor}. "
        
        if risk_level in ["High", "Medium"]:
            summary += "Recommend manual investigation."
        else:
            summary += "Claim appears legitimate."
        
        return summary
