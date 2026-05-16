# Simple test file for feature_extraction.py
# Import the function from the feature extraction file
from feature_extraction import extract_features

# Ask the user to enter a URL
url = input("Enter a URL to test: ")

# Extract the features using the function
features = extract_features(url)

# Print the extracted features clearly
print("Extracted features for the URL:")
print(features)
