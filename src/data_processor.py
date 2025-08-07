"""
Data processing utilities for the Health Risk Prediction Project.
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.impute import SimpleImputer
from typing import Tuple, Optional


class HealthDataProcessor:
    """Class for processing health data for risk prediction."""
    
    def __init__(self):
        """Initialize the data processor."""
        self.scaler = StandardScaler()
        self.imputer = SimpleImputer(strategy='mean')
        self.label_encoders = {}
        self.is_fitted = False
        
    def fit_transform(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Fit the processor and transform the data.
        
        Args:
            data: Input DataFrame with health data
            
        Returns:
            Processed DataFrame
        """
        return self.fit(data).transform(data)
    
    def fit(self, data: pd.DataFrame) -> 'HealthDataProcessor':
        """
        Fit the processor to the data.
        
        Args:
            data: Input DataFrame
            
        Returns:
            Self for method chaining
        """
        # Handle missing values
        numeric_columns = data.select_dtypes(include=[np.number]).columns
        self.imputer.fit(data[numeric_columns])
        
        # Fit scaler
        self.scaler.fit(data[numeric_columns])
        
        # Fit label encoders for categorical variables
        categorical_columns = data.select_dtypes(include=['object']).columns
        for col in categorical_columns:
            self.label_encoders[col] = LabelEncoder()
            self.label_encoders[col].fit(data[col].dropna())
        
        self.is_fitted = True
        return self
    
    def transform(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Transform the data using fitted parameters.
        
        Args:
            data: Input DataFrame
            
        Returns:
            Transformed DataFrame
        """
        if not self.is_fitted:
            raise ValueError("Processor must be fitted before transforming data.")
        
        data_processed = data.copy()
        
        # Handle missing values
        numeric_columns = data.select_dtypes(include=[np.number]).columns
        data_processed[numeric_columns] = self.imputer.transform(data[numeric_columns])
        
        # Scale numeric features
        data_processed[numeric_columns] = self.scaler.transform(data_processed[numeric_columns])
        
        # Encode categorical variables
        for col, encoder in self.label_encoders.items():
            if col in data_processed.columns:
                data_processed[col] = encoder.transform(data_processed[col].fillna('Unknown'))
        
        return data_processed
    
    def inverse_transform(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Inverse transform the data.
        
        Args:
            data: Transformed DataFrame
            
        Returns:
            Original scale DataFrame
        """
        if not self.is_fitted:
            raise ValueError("Processor must be fitted before inverse transforming data.")
        
        data_original = data.copy()
        
        # Inverse scale numeric features
        numeric_columns = data.select_dtypes(include=[np.number]).columns
        data_original[numeric_columns] = self.scaler.inverse_transform(data[numeric_columns])
        
        # Inverse encode categorical variables
        for col, encoder in self.label_encoders.items():
            if col in data_original.columns:
                data_original[col] = encoder.inverse_transform(data_original[col].astype(int))
        
        return data_original


def load_health_data(file_path: str) -> pd.DataFrame:
    """
    Load health data from file.
    
    Args:
        file_path: Path to the data file
        
    Returns:
        Loaded DataFrame
    """
    if file_path.endswith('.csv'):
        return pd.read_csv(file_path)
    elif file_path.endswith(('.xlsx', '.xls')):
        return pd.read_excel(file_path)
    elif file_path.endswith('.json'):
        return pd.read_json(file_path)
    else:
        raise ValueError(f"Unsupported file format: {file_path}")


def split_data(data: pd.DataFrame, target_column: str, 
               test_size: float = 0.2, random_state: int = 42) -> Tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    """
    Split data into training and testing sets.
    
    Args:
        data: Input DataFrame
        target_column: Name of the target column
        test_size: Proportion of data to use for testing
        random_state: Random seed for reproducibility
        
    Returns:
        Tuple of (X_train, X_test, y_train, y_test)
    """
    from sklearn.model_selection import train_test_split
    
    X = data.drop(target_column, axis=1)
    y = data[target_column]
    
    return train_test_split(X, y, test_size=test_size, random_state=random_state)


def create_features(data: pd.DataFrame) -> pd.DataFrame:
    """
    Create additional features from existing data.
    
    Args:
        data: Input DataFrame
        
    Returns:
        DataFrame with additional features
    """
    data_features = data.copy()
    
    # Example feature engineering
    if 'age' in data_features.columns and 'bmi' in data_features.columns:
        data_features['age_bmi_interaction'] = data_features['age'] * data_features['bmi']
    
    if 'blood_pressure' in data_features.columns:
        data_features['high_blood_pressure'] = (data_features['blood_pressure'] > 140).astype(int)
    
    if 'cholesterol' in data_features.columns:
        data_features['high_cholesterol'] = (data_features['cholesterol'] > 240).astype(int)
    
    return data_features 