# Models Directory

This directory contains trained machine learning models and model-related files for the Health Risk Prediction Project.

## Directory Structure

```
models/
├── trained/       # Saved model files (.pkl, .joblib, .h5)
├── evaluation/    # Model evaluation results and metrics
├── configs/       # Model configuration files
└── README.md      # This file
```

## Model Files

### Supported Formats
- **Pickle (.pkl)**: Python's built-in serialization
- **Joblib (.joblib)**: Optimized for NumPy arrays and scikit-learn models
- **HDF5 (.h5, .hdf5)**: For deep learning models (TensorFlow/Keras)

### Naming Convention
Use descriptive names for your model files:
- `health_risk_classifier_v1.pkl`
- `xgboost_model_v2.joblib`
- `ensemble_model_final.h5`

## Model Evaluation

Store model evaluation results in the `evaluation/` directory:
- Performance metrics (accuracy, precision, recall, F1-score)
- ROC curves and confusion matrices
- Feature importance plots
- Cross-validation results

## Model Configuration

Keep model configuration files in the `configs/` directory:
- Hyperparameter settings
- Feature engineering parameters
- Data preprocessing configurations

## Best Practices

1. **Version Control**: Use version numbers in model filenames
2. **Documentation**: Document model performance and parameters
3. **Backup**: Keep backups of important models
4. **Testing**: Test models before deployment
5. **Monitoring**: Track model performance over time

## Loading Models

Example code for loading saved models:

```python
# Using pickle
import pickle
with open('models/trained/health_risk_classifier_v1.pkl', 'rb') as f:
    model = pickle.load(f)

# Using joblib
import joblib
model = joblib.load('models/trained/xgboost_model_v2.joblib')

# Using TensorFlow/Keras
from tensorflow import keras
model = keras.models.load_model('models/trained/ensemble_model_final.h5')
```

## Model Registry

Consider maintaining a model registry with:
- Model version
- Training date
- Performance metrics
- Data version used for training
- Model description and purpose 