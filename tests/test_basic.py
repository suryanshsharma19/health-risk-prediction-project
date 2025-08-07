"""
Basic tests for the Health Risk Prediction Project.
"""

import unittest
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


class TestHealthRiskPrediction(unittest.TestCase):
    """Test cases for health risk prediction functionality."""
    
    def setUp(self):
        """Set up test data."""
        # Create sample data for testing
        np.random.seed(42)
        n_samples = 1000
        
        # Generate synthetic health data
        self.data = pd.DataFrame({
            'age': np.random.normal(50, 15, n_samples),
            'bmi': np.random.normal(25, 5, n_samples),
            'blood_pressure': np.random.normal(120, 20, n_samples),
            'cholesterol': np.random.normal(200, 40, n_samples),
            'blood_sugar': np.random.normal(100, 20, n_samples),
            'smoking': np.random.choice([0, 1], n_samples, p=[0.7, 0.3]),
            'exercise': np.random.choice([0, 1], n_samples, p=[0.6, 0.4])
        })
        
        # Create target variable (health risk)
        self.data['health_risk'] = (
            (self.data['age'] > 60).astype(int) +
            (self.data['bmi'] > 30).astype(int) +
            (self.data['blood_pressure'] > 140).astype(int) +
            (self.data['cholesterol'] > 240).astype(int) +
            (self.data['blood_sugar'] > 126).astype(int) +
            self.data['smoking'] +
            (1 - self.data['exercise'])
        )
        self.data['health_risk'] = (self.data['health_risk'] >= 3).astype(int)
        
        # Prepare features and target
        self.features = self.data.drop('health_risk', axis=1)
        self.target = self.data['health_risk']
        
    def test_data_shape(self):
        """Test that data has expected shape."""
        self.assertEqual(self.data.shape[0], 1000)
        self.assertEqual(self.data.shape[1], 8)  # 7 features + 1 target
        
    def test_no_missing_values(self):
        """Test that there are no missing values in the data."""
        self.assertEqual(self.data.isnull().sum().sum(), 0)
        
    def test_target_distribution(self):
        """Test that target variable has reasonable distribution."""
        risk_count = self.target.sum()
        self.assertGreater(risk_count, 0)
        self.assertLess(risk_count, len(self.target))
        
    def test_model_training(self):
        """Test that a simple model can be trained."""
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            self.features, self.target, test_size=0.2, random_state=42
        )
        
        # Train model
        model = RandomForestClassifier(n_estimators=10, random_state=42)
        model.fit(X_train, y_train)
        
        # Make predictions
        y_pred = model.predict(X_test)
        
        # Check accuracy
        accuracy = accuracy_score(y_test, y_pred)
        self.assertGreater(accuracy, 0.5)  # Should be better than random
        
    def test_feature_importance(self):
        """Test that model provides feature importance."""
        model = RandomForestClassifier(n_estimators=10, random_state=42)
        model.fit(self.features, self.target)
        
        # Check feature importance
        importance = model.feature_importances_
        self.assertEqual(len(importance), len(self.features.columns))
        self.assertTrue(all(importance >= 0))
        self.assertAlmostEqual(sum(importance), 1.0, places=5)


if __name__ == '__main__':
    unittest.main() 