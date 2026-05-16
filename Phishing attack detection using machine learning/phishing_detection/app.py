# Import necessary libraries
from flask import Flask, request, render_template, flash
import joblib
import pandas as pd
from feature_extraction import extract_features
import re

# Create the Flask app
app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Needed for flash messages

# Load the trained model
try:
    model = joblib.load('phishing_model.pkl')
except FileNotFoundError:
    model = None
    print("Warning: phishing_model.pkl not found. Please run train_model.py first.")

# Load the feature names
try:
    feature_names = joblib.load('feature_names.pkl')
except FileNotFoundError:
    feature_names = None
    print("Warning: feature_names.pkl not found. Please run train_model.py first.")

# Load the model accuracy
try:
    with open('accuracy.txt', 'r') as f:
        accuracy = float(f.read().strip())
except FileNotFoundError:
    accuracy = "Not available"
    print("Warning: accuracy.txt not found. Please run train_model.py first.")

# Function to validate URL
def is_valid_url(url):
    url_pattern = re.compile(
        r'^https?://'  # http:// or https://
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'  # domain...
        r'localhost|'  # localhost...
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # ...or ip
        r'(?::\d+)?'  # optional port
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    return url_pattern.match(url) is not None

# Home route - displays the main page
@app.route('/')
def home():
    return render_template('index.html', accuracy=accuracy)

# Predict route - handles URL input and prediction
@app.route('/predict', methods=['POST'])
def predict():
    # Get the URL from the form
    url = request.form['url'].strip()

    # Validate URL
    if not url:
        flash("Please enter a URL.", "error")
        return render_template('index.html', accuracy=accuracy)

    if not is_valid_url(url):
        flash("Please enter a valid URL (starting with http:// or https://).", "error")
        return render_template('index.html', accuracy=accuracy)

    # Check if model is loaded
    if model is None or feature_names is None:
        flash("Model not loaded. Please ensure train_model.py has been run.", "error")
        return render_template('index.html', accuracy=accuracy)

    # Extract features from the URL
    features = extract_features(url)

    # Create DataFrame with feature names for prediction
    features_df = pd.DataFrame([features], columns=feature_names)

    # Make prediction using the model
    prediction = model.predict(features_df)

    # Get prediction probabilities for confidence
    prob = model.predict_proba(features_df)[0]
    confidence = max(prob) * 100
    confidence_message = f"{confidence:.2f}%"

    # Determine the result (assuming 1 = Phishing, 0 = Legitimate)
    result = "Phishing Website" if prediction[0] == 1 else "Legitimate Website"

    # Create a message based on the result
    if prediction[0] == 1:
        message = "Warning: This site may be phishing. Do not enter personal information."
    else:
        message = "This site appears legitimate. Proceed with caution."

    # Return the result, URL, and message to the template
    return render_template('index.html', url=url, prediction=result, message=message, confidence=confidence_message, accuracy=accuracy)

# Run the app
if __name__ == "__main__":
    app.run(debug=True)
