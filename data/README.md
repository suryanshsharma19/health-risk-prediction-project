# Data Directory

This directory contains all the datasets used in the Health Risk Prediction Project.

## Directory Structure

```
data/
├── raw/           # Original, unprocessed datasets
├── processed/     # Cleaned and processed datasets
└── README.md      # This file
```

## Data Sources

Place your health-related datasets in the appropriate subdirectory:

- **raw/**: Original datasets as received from data sources
- **processed/**: Cleaned, transformed, and feature-engineered datasets

## Data Format

Supported file formats:
- CSV (.csv)
- Excel (.xlsx, .xls)
- JSON (.json)
- Parquet (.parquet)
- HDF5 (.h5, .hdf5)

## Data Privacy

⚠️ **Important**: Ensure that any health data you use complies with privacy regulations (HIPAA, GDPR, etc.) and is properly anonymized before uploading to this repository.

## Adding New Data

1. Place raw data files in the `raw/` directory
2. Update the notebook to reference the correct file paths
3. Document any data preprocessing steps in your notebooks
4. Save processed data in the `processed/` directory

## Data Dictionary

If you have a data dictionary or schema documentation, please include it in this directory or reference it in your notebooks. 