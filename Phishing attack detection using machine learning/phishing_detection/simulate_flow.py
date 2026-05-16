# Simulate the full user flow for testing
from feature_extraction import extract_features
import joblib

# Step 1: Simulate user opening the Flask app
print("Step 1: User opens the Flask app at http://127.0.0.1:5000/")
print("App loads successfully (assuming it's running).")

# Step 2: Simulate user entering a URL
url = "https://example-bank-login.com"  # Example phishing-like URL
print(f"\nStep 2: User enters URL: {url}")

# Step 3: Features are extracted
print("\nStep 3: Extracting features...")
features = extract_features(url)
print(f"Extracted features: {features}")

# Step 4: ML model predicts result
print("\nStep 4: Loading model and predicting...")
model = joblib.load('phishing_model.pkl')
feature_names = joblib.load('feature_names.pkl')
import pandas as pd
features_df = pd.DataFrame([features], columns=feature_names)
prediction = model.predict(features_df)
prob = model.predict_proba(features_df)[0]
confidence = max(prob) * 100
result = "Phishing Website" if prediction[0] == 1 else "Legitimate Website"
print(f"Prediction: {result}")
print(f"Confidence: {confidence:.2f}%")

# Step 5: Output shown in browser
print("\nStep 5: Output displayed in browser:")
print(f"- URL Checked: {url}")
print(f"- Prediction Result: {result}")
print(f"- Confidence: {confidence:.2f}%")
print("- Warning/Safe Message: Based on prediction")
print("- Model Accuracy: Loaded from accuracy.txt")

print("\nSimulation complete. Check for any failures below.")
