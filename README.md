# Customer Churn Prediction

A machine learning application to predict customer churn for a telecommunications company.

## Project Overview

This project implements a machine learning model to predict whether a customer will churn (leave the service) based on various features such as tenure, monthly charges, and total charges. The project includes a complete workflow from data analysis to model deployment via a web application.

## Folder Structure

```
├── app/                      # Flask web application
│   ├── app.py                # Main Flask application
│   ├── static/               # Static files (CSS, JS)
│   │   └── style.css         # CSS styling
│   └── templates/            # HTML templates
│       └── index.html        # Main page template
├── data/                     # Data directory
│   └── WA_Fn-UseC_-Telco-Customer-Churn.csv  # Telco customer churn dataset
├── models/                   # Directory for saved models
│   └── churn_model.pkl       # Saved model file (after training)
├── model_training.ipynb      # Jupyter notebook for model development
├── requirements.txt          # Project dependencies
└── README.md                 # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. Clone this repository
2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

### Running the Model Training

1. Open the Jupyter notebook:
   ```
   jupyter notebook model_training.ipynb
   ```
2. Follow the step-by-step process in the notebook to:
   - Understand the data
   - Clean and preprocess the data
   - Perform exploratory data analysis
   - Train and evaluate models
   - Save the best model

### Running the Web Application

1. After training and saving the model, start the Flask application:
   ```
   cd app
   python app.py
   ```
2. Open your browser and navigate to `http://127.0.0.1:5000/`
3. Enter customer information in the form to get churn predictions

## Model Development Process

The model development follows these steps:

1. Problem Definition
2. Data Collection
3. Data Understanding
4. Data Cleaning
5. Exploratory Data Analysis (EDA)
6. Feature Engineering
7. Data Splitting (Train/Test)
8. Model Selection
9. Model Training
10. Model Evaluation
11. Model Optimization
12. Interpretation & Visualization
13. Model Saving

## Web Application

The web application provides a simple interface for users to input customer information and receive churn predictions. The application displays both the prediction result and the probability of churn.