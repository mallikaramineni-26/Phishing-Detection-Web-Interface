# Import necessary libraries
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import joblib
import numpy as np

# Step 1: Load the CSV dataset
# Assuming the dataset is in a 'data' folder within the project
df = pd.read_csv('data/phishing.csv')

# Step 2: Display the first 5 rows to understand the data
print("First 5 rows of the dataset:")
print(df.head())

# Step 3: Show the shape of the dataset (number of rows and columns)
print("\nShape of the dataset (rows, columns):")
print(df.shape)

# Note: For a real project, use a larger dataset. This is a small sample for demonstration.
if df.shape[0] < 100:
    print("Warning: Dataset is small. In production, use more data to avoid overfitting.")

# Step 4: Show null values in each column
print("\nNull values in each column:")
print(df.isnull().sum())

# Step 5: Split features (X) and target (y)
# Assuming the target column is named 'label' (change if different in your dataset)
X = df.drop('label', axis=1)  # Features: all columns except 'label'
y = df['label']  # Target: the 'label' column

# Optional: Display shapes of X and y
print("\nShape of features (X):", X.shape)
print("Shape of target (y):", y.shape)

# Step 6: Perform cross-validation to get a better accuracy estimate
model_cv = RandomForestClassifier(random_state=42, n_estimators=100)
cv_scores = cross_val_score(model_cv, X, y, cv=5, scoring='accuracy')
print(f"\nCross-validation scores: {cv_scores}")
print(f"Mean CV accuracy: {cv_scores.mean():.2f} (+/- {cv_scores.std() * 2:.2f})")

# Step 7: Split the data into training and testing sets
# This divides the data so we can train on one part and test on another
# For small datasets, consider using cross-validation instead
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 8: Train the Random Forest model
# Create the model and teach it using the training data
model = RandomForestClassifier(random_state=42, n_estimators=100)  # Added n_estimators for better default
model.fit(X_train, y_train)

# Step 9: Make predictions on the test data
# Use the trained model to guess labels for the test set
y_pred = model.predict(X_test)

# Step 10: Evaluate the model
# Check how well the model performed
accuracy = accuracy_score(y_test, y_pred)
print("\nTest Accuracy:", accuracy)
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Save the accuracy to a file for the Flask app (using CV mean for more realistic estimate)
cv_accuracy = cv_scores.mean()
with open('accuracy.txt', 'w') as f:
    f.write(str(cv_accuracy))

# Step 11: Save the model for later use (e.g., in Flask app)
# This saves the trained model to a file
joblib.dump(model, 'phishing_model.pkl')

# Also save the feature column names (useful for the Flask app to know input order)
joblib.dump(list(X.columns), 'feature_names.pkl')

print("\nModel training complete. Files saved: phishing_model.pkl, feature_names.pkl, accuracy.txt")
print(f"Final model accuracy estimate: {cv_accuracy:.2f}")
