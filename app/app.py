from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import pandas as pd
import os

app = Flask(__name__)

# Load the trained model, scaler, and training columns
def load_model():
    model_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models', 'churn_model.pkl')
    scaler_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models', 'scaler.pkl')
    columns_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models', 'training_columns.pkl')
    
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    with open(scaler_path, 'rb') as f:
        scaler = pickle.load(f)
    with open(columns_path, 'rb') as f:
        training_columns = pickle.load(f)
        
    return model, scaler, training_columns

model, scaler, training_columns = load_model()

@app.route('/')
def home():
    """
    Home route that renders the index.html template with the prediction form
    """
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """
    Prediction route that processes form data and returns churn prediction as JSON
    """
    if request.method == 'POST':
        try:
            # Get form data
            form_data = request.form.to_dict()
            
            # Create a DataFrame with the correct columns and order
            input_df = pd.DataFrame([form_data])
            
            # Convert data types to match training data
            for col in input_df.columns:
                if col in ['tenure', 'MonthlyCharges', 'TotalCharges']:
                    input_df[col] = pd.to_numeric(input_df[col], errors='coerce')
            
            # One-hot encode categorical features
            input_df = pd.get_dummies(input_df).reindex(columns=training_columns, fill_value=0)

            # Scale the features
            scaled_features = scaler.transform(input_df)
            
            # Make prediction
            prediction = model.predict(scaled_features)
            probability = model.predict_proba(scaled_features)[:, 1]
            
            churn_status = 'Yes' if prediction[0] == 1 else 'No'
            confidence = f'{probability[0] * 100:.2f}%'
            
            # Return prediction as a JSON response
            return jsonify({'prediction': churn_status, 'confidence': confidence})
        
        except Exception as e:
            # Return error as a JSON response with a 400 status code
            return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)