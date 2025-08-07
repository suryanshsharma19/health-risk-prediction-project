# Setup Guide

This guide will help you set up the Health Risk Prediction Project on your local machine.

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8 or higher** - Download from [python.org](https://www.python.org/downloads/)
- **Git** - Download from [git-scm.com](https://git-scm.com/downloads)
- **Jupyter Notebook or JupyterLab** - Will be installed via pip

## Step-by-Step Setup

### 1. Clone the Repository

```bash
git clone https://github.com/suryanshsharma19/health-risk-prediction-project.git
cd health-risk-prediction-project
```

### 2. Create a Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Verify Installation

```bash
python -c "import pandas, numpy, sklearn, matplotlib, seaborn; print('All packages installed successfully!')"
```

### 5. Launch Jupyter Notebook

```bash
jupyter notebook
```

This will open Jupyter in your default web browser. Navigate to the `notebooks/` directory and open `health-risk-prediction-notebook.ipynb`.

## Project Structure Explanation

```
health-risk-prediction-project/
├── data/                   # Place your datasets here
│   ├── raw/               # Original, unprocessed data
│   └── processed/         # Cleaned and processed data
├── models/                # Trained models and model files
├── notebooks/             # Jupyter notebooks
│   └── health-risk-prediction-notebook.ipynb
├── src/                   # Source code (if you create Python modules)
├── tests/                 # Unit tests
├── docs/                  # Documentation
├── assets/                # Images, charts, etc.
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore rules
└── README.md             # Project documentation
```

## Data Setup

1. Create the data directories:
```bash
mkdir -p data/raw data/processed
```

2. Place your health datasets in the `data/raw/` directory

3. Update the notebook to point to your data files

## Common Issues and Solutions

### Issue: Package Installation Errors
**Solution**: Try upgrading pip first:
```bash
pip install --upgrade pip
```

### Issue: Jupyter Not Found
**Solution**: Install Jupyter explicitly:
```bash
pip install jupyter
```

### Issue: Virtual Environment Not Activating
**Solution**: Make sure you're in the correct directory and the virtual environment exists.

### Issue: Import Errors in Notebook
**Solution**: Ensure your virtual environment is activated and all packages are installed.

## Development Workflow

1. **Data Preparation**: Place raw data in `data/raw/`
2. **Analysis**: Work in Jupyter notebooks in `notebooks/`
3. **Model Training**: Train models and save them in `models/`
4. **Testing**: Write tests in `tests/`
5. **Documentation**: Update docs in `docs/`

## Next Steps

After setup, you can:

1. Open the main notebook and follow the analysis
2. Add your own datasets to the `data/` directory
3. Modify the models and algorithms as needed
4. Create additional notebooks for specific analyses
5. Add your own Python modules in the `src/` directory

## Getting Help

If you encounter issues:

1. Check the [README.md](../README.md) for general information
2. Review the [project overview](project_overview.md) for context
3. Search for similar issues in the project's issue tracker
4. Create a new issue with detailed error information 