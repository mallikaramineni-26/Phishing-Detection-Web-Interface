# Mini Project Report: Phishing Website Detection Using Machine Learning

**Submitted by:** [Your Name]  
**Roll Number:** [Your Roll Number]  
**Branch:** Computer Science and Engineering (CSE)  
**Semester:** [Your Semester]  
**Date:** March 31, 2026  

---

## 1. Abstract
Phishing attacks pose a significant threat to online security, tricking users into revealing sensitive information. This project develops a machine learning-based web application to detect phishing websites. Using a Random Forest algorithm trained on URL features, the system classifies websites as phishing or legitimate. Built with Python and Flask, it provides a user-friendly interface for real-time detection, demonstrating practical applications of AI in cybersecurity.

## 2. Introduction
With the rise of internet usage, phishing has become a common cyber threat. Attackers create fake websites mimicking legitimate ones to steal data. Traditional detection methods rely on blacklists, which are ineffective against new threats. Machine learning offers a proactive approach by analyzing URL patterns. This project implements a web-based tool using supervised learning to identify phishing sites, educating users on safe browsing.

## 3. Problem Statement
Phishing websites deceive users by appearing trustworthy, leading to data breaches. Existing tools like antivirus software or browser extensions have limitations, such as delayed updates or inability to detect novel attacks. There is a need for an accessible, ML-powered system that analyzes URLs in real-time to warn users instantly.

## 4. Objectives
- To develop a machine learning model for accurate phishing detection.
- To create a web application for user interaction.
- To extract relevant features from URLs for classification.
- To evaluate the model's performance and display results.
- To promote awareness of phishing threats through an educational tool.

## 5. Existing System
Current phishing detection methods include:
- **Blacklist-based systems**: Maintain lists of known phishing sites, but fail against new domains.
- **Heuristic rules**: Use predefined rules (e.g., checking for HTTPS), but are not adaptive.
- **Browser tools**: Extensions like Google Safe Browsing provide warnings, but require constant updates.
These systems are reactive and lack real-time, intelligent analysis.

## 6. Proposed System
The proposed system uses machine learning to analyze URLs dynamically. Users input a URL via a web interface, features are extracted, and a trained Random Forest model predicts the risk. Results are displayed with explanations, including model accuracy. The system is lightweight, requiring no installation, and focuses on simplicity for educational purposes.

## 7. Technologies Used
- **Python**: Programming language for development.
- **Flask**: Web framework for the application.
- **Scikit-learn**: Library for machine learning algorithms.
- **Pandas and NumPy**: For data manipulation.
- **Joblib**: For model serialization.
- **HTML/CSS**: For the user interface.
- **IntelliJ IDEA**: IDE for coding.

## 8. System Architecture
The architecture follows a client-server model:
- **Client**: Web browser for user input and result display.
- **Server**: Flask application handling requests, feature extraction, and prediction.
- **Model Layer**: Pre-trained Random Forest model loaded from file.
- **Data Layer**: CSV dataset for training, stored locally.
The flow: User → Form Submission → Feature Extraction → Model Prediction → Result Display.

## 9. Modules Description
- **Data Preparation Module**: Loads and preprocesses the phishing dataset.
- **Feature Extraction Module**: Analyzes URLs to extract features like length, special characters, and domain details.
- **Model Training Module**: Trains the Random Forest classifier and saves the model.
- **Web Application Module**: Flask routes for homepage and prediction, rendering HTML templates.
- **User Interface Module**: HTML form for input, CSS for styling, and result display.

## 10. Advantages
- **Accuracy**: ML model provides high detection rates.
- **Real-time**: Instant predictions without external dependencies.
- **User-friendly**: Simple web interface accessible to all.
- **Educational**: Displays features and accuracy to teach users.
- **Scalable**: Can be extended with more features or models.

## 11. Limitations
- **Dataset Dependency**: Accuracy relies on the quality and size of training data.
- **Feature Scope**: Limited to URL-based features; doesn't check site content.
- **False Positives**: May misclassify some legitimate sites.
- **Offline Operation**: Requires local setup; not cloud-based.

## 12. Future Scope
- Integrate advanced features like domain age or SSL certificate checks.
- Add user authentication and history tracking.
- Deploy on cloud platforms for wider access.
- Expand to mobile apps or browser extensions.
- Use deep learning for improved accuracy.

## 13. Conclusion
This project successfully demonstrates machine learning's role in combating phishing. The system offers a practical tool for detection, with room for enhancements. It highlights the importance of AI in cybersecurity and serves as a foundation for further research. Through this work, users gain awareness and tools to stay safe online.

---

**References**
- UCI Machine Learning Repository for phishing datasets.
- Scikit-learn documentation.
- Flask web framework guides.

**Declaration**  
I declare that this project is my original work and has not been submitted elsewhere.

**Signature:**  
[Your Name]
