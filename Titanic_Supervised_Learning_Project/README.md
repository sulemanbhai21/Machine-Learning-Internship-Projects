# Titanic Supervised Learning Project

## Overview

This project applies supervised machine learning techniques on the Titanic dataset to predict passenger survival.

The project includes complete machine learning workflow and deployment using a Flask web application.

Workflow:

* Data Cleaning
* Feature Engineering
* Feature Encoding
* Feature Scaling
* Model Training
* Model Evaluation
* Visualization
* Web Application Development

---

## Dataset

Dataset Used:

Titanic Train Dataset

Dataset Information:

* Rows: 891
* Columns: 12

Target Variable:

Survived

---

## Project Structure

Titanic_Supervised_Learning_Project/

app.py

dataset/

models/
├── Linear_Regression.pkl
├── decision_tree.pkl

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
├── correlation_heatmap.png
├── actual_vs_predicted.png
├── model_comparison.png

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

## Data Preprocessing

### Data Cleaning

Performed:

* Filled missing values in Age using Median
* Filled missing values in Embarked using Mode
* Removed Cabin column

---

### Feature Engineering

Created:

* FamilySize
* Title

Formula:

FamilySize = SibSp + Parch + 1

Purpose:

Represents total family members travelling together.

---

### Feature Encoding

Converted categorical values:

Sex:

* male → 0
* female → 1

Embarked:

* S → 0
* C → 1
* Q → 2

Title:

Converted extracted titles into numerical values.

---

### Feature Scaling

Applied StandardScaler on:

* Age
* Fare
* FamilySize

Purpose:

Normalize numerical values and improve learning performance.

---

## Models Implemented

### Linear Regression

Evaluation Results:

Mean Squared Error:

0.136

Mean Absolute Error:

0.284

R² Score:

0.440

---

### Decision Tree

Evaluation Results:

Mean Squared Error:

0.204

Mean Absolute Error:

0.220

R² Score:

0.160

---

## Model Comparison

Linear Regression produced better overall performance.

Reason:

* Lower Mean Squared Error
* Higher R² Score

Decision Tree achieved lower MAE but lower overall predictive quality.

Selected Model for Deployment:

Decision Tree

Reason:

Used to create interactive browser-based survival prediction.

---

## Visualizations

Generated Visualizations:

* correlation_heatmap.png
* actual_vs_predicted.png
* model_comparison.png

Purpose:

Understand relationships and compare model performance.

---

## Initial Issue and Resolution

Issue:

Initially used an incorrect Titanic dataset.

Dataset Size:

418 rows

Problem:

Generated unrealistic evaluation results.

Resolution:

Downloaded and used correct Titanic Train Dataset.

Rows:

891

Retrained and evaluated both models.

---

## Web Application

A Flask-based web application was developed.

Features:

* Browser-based passenger input
* Survival prediction
* Interactive UI
* Real-time output

User Inputs:

* Passenger Class
* Sex
* Age
* Fare
* Embarked
* Title

Run Application:

```bash
python app.py
```

Open Browser:

```plaintext
http://127.0.0.1:5000
```

---

## Generated Outputs

Models:

* Linear_Regression.pkl
* decision_tree.pkl

Reports:

* project_report.md

Screenshots:

* home_page.png
* prediction_result.png
* correlation_heatmap.png
* actual_vs_predicted.png
* model_comparison.png

---

## Project Workflow

Raw Dataset

↓

Data Cleaning

↓

Feature Engineering

↓

Feature Encoding

↓

Feature Scaling

↓

Model Training

↓

Model Evaluation

↓

Flask Web Application

↓

Browser Prediction

---

## Conclusion

Successfully implemented supervised machine learning on the Titanic dataset.

Completed:

* Data preprocessing
* Feature engineering
* Model training
* Model evaluation
* Visualization
* Web application development

Final Best Model:

Linear Regression

Final Outcome:

Passenger survival prediction was successfully implemented and deployed through a browser-based web application.
