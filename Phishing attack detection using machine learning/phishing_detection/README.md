# Phishing Website Detection Using Machine Learning

## Abstract
This project is a web-based application that uses machine learning to detect phishing websites. Users can enter a URL, and the system analyzes it using a trained Random Forest model to classify it as phishing or legitimate. The project demonstrates the application of machine learning in cybersecurity, built with Python and Flask for a simple, user-friendly interface.

## Features
- **URL Input**: Users enter a website URL through a web form.
- **Feature Extraction**: Automatically extracts key features from the URL (e.g., length, presence of special characters).
- **Prediction**: Uses a trained machine learning model to predict if the site is phishing or legitimate.
- **Result Display**: Shows the prediction, checked URL, and a safety message.
- **Model Accuracy**: Displays the accuracy of the trained model.
- **Responsive UI**: Clean, card-based design with color-coded results.

## Technologies Used
- **Python**: Core programming language.
- **Flask**: Web framework for the backend.
- **Scikit-learn**: For machine learning (Random Forest algorithm).
- **Pandas & NumPy**: For data handling.
- **Joblib**: For saving and loading the ML model.
- **HTML/CSS**: For the frontend interface.
- **IntelliJ IDEA**: IDE for development.

## Folder Structure
```
phishing_detection/
├── app.py                    # Flask web application
├── train_model.py            # Script to train the ML model
├── feature_extraction.py     # Functions to extract URL features
├── test_features.py          # Test script for feature extraction
├── requirements.txt          # Python dependencies
├── phishing_model.pkl        # Saved trained model
├── feature_names.pkl         # Saved feature names
├── accuracy.txt              # Saved model accuracy
├── data/
│   └── phishing.csv          # Dataset for training
├── templates/
│   └── index.html            # HTML template for the web page
├── static/
│   └── css/
│       └── style.css         # CSS styles for the UI
└── README.md                 # This file
```

## How to Run the Project in IntelliJ IDEA
1. **Install Dependencies**: Open IntelliJ terminal in the `phishing_detection` folder and run `pip install -r requirements.txt`.
2. **Prepare Dataset**: Place your phishing dataset (CSV format) in `data/phishing.csv`.
3. **Train the Model**: Run `train_model.py` to train and save the model (generates `phishing_model.pkl`, `accuracy.txt`, etc.).
4. **Test Features** (Optional): Run `test_features.py` to verify feature extraction.
5. **Run the App**: Run `app.py`. Open `http://127.0.0.1:5000/` in a browser.
6. **Use the App**: Enter a URL and click "Check URL" to see the prediction.

## Sample Output
- **Input**: User enters `https://example-bank-login.com`.
- **Output**:
  - Model Accuracy: 95.50%
  - URL Checked: https://example-bank-login.com
  - Prediction Result: Phishing Website
  - Warning: This site may be phishing. Do not enter personal information.
- The result box turns red for phishing alerts.

## Future Enhancements
- Add more features like checking for HTTPS certificates or domain age.
- Implement user authentication for saving prediction history.
- Integrate with a database to store results.
- Improve UI with animations or dark mode.
- Expand the model to detect other types of cyber threats.
