# Diabetes Prediction Using Machine Learning

## Overview

This project predicts whether a patient is diabetic or non-diabetic using machine learning techniques.

A Flask-based web application was developed to allow users to enter patient details and receive prediction results directly in the browser.

---

## Dataset

Dataset Used:

Pima Indians Diabetes Dataset

Features:

* Pregnancies
* Glucose
* BloodPressure
* SkinThickness
* Insulin
* BMI
* DiabetesPedigreeFunction
* Age

Target:

Outcome

* 0 → Non-Diabetic
* 1 → Diabetic

---

## Project Structure

Diabetes_Prediction_Project/

app.py

dataset/

models/
├── diabetes_model.pkl
├── scaler.pkl

templates/
├── index.html
├── result.html

static/
├── style.css

notebooks/

reports/
├── project_report.md

screenshots/
├── home_page.png
├── prediction_result.png

README.md

requirements.txt

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn
* Flask
* Joblib

---

## Workflow

1. Load Dataset
2. Data Cleaning
3. Feature Scaling
4. Train Models
5. Evaluate Models
6. Save Model
7. Build Flask App
8. Predict Through Browser

---

## Models Implemented

* Logistic Regression
* Decision Tree
* Random Forest

Final Selected Model:

Logistic Regression

---

## Evaluation Results

Accuracy:

75%

Precision:

67%

Recall:

62%

F1 Score:

64%

Confusion Matrix:

[[82 17]
[21 34]]

---

## Web Application

Features:

* Browser-based input
* Attractive UI
* Real-time prediction

Run Application:

```bash
python app.py
```

Open:

```plaintext
http://127.0.0.1:5000
```

---

## Generated Outputs

Models:

* diabetes_model.pkl
* scaler.pkl

Reports:

* project_report.md

Screenshots:

* home_page.png
* prediction_result.png

---

## Conclusion

Successfully developed a diabetes prediction system using machine learning and deployed it through a Flask web application.

Final Outcome:

Users can enter medical information and receive diabetes prediction directly from the browser.

---

## Author

Name: Shaik Suleman

Field: Artificial Intelligence and Machine Learning (AIML)
