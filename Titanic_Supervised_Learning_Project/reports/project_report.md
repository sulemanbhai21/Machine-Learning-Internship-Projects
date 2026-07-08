# Titanic Supervised Learning Project Report

## Project Title

Titanic Survival Prediction using Supervised Machine Learning

---

## Objective

The objective of this project was to apply supervised machine learning techniques on the Titanic dataset after performing data cleaning and feature engineering to predict passenger survival.

Additionally, a Flask-based web application was developed to allow browser-based survival prediction.

---

## Dataset

Dataset Used:

Titanic Train Dataset

Dataset Information:

Rows: 891

Columns: 12

Target Variable:

Survived

Selected Input Features:

* Pclass
* Sex
* Age
* Fare
* Embarked
* Title

---

## Data Cleaning

Performed preprocessing operations:

1. Filled missing Age values using Median.
2. Filled missing Embarked values using Mode.
3. Removed Cabin column due to excessive missing values.
4. Verified duplicate records.

Result:

Dataset prepared for supervised learning.

---

## Feature Engineering

Additional features were created to improve learning performance.

### FamilySize

Formula:

FamilySize = SibSp + Parch + 1

Purpose:

Represents total family members travelling together.

---

### Title Extraction

Passenger titles were extracted from Name.

Examples:

* Mr
* Mrs
* Miss
* Master

Converted into numerical values.

---

## Feature Encoding

Converted categorical values into numerical format.

Sex:

* male → 0
* female → 1

Embarked:

* S → 0
* C → 1
* Q → 2

---

## Feature Scaling

Applied StandardScaler on:

* Age
* Fare
* FamilySize

Purpose:

Normalize values and improve model performance.

---

## Initial Mistake and Resolution

### Initial Issue

Initially, an incorrect Titanic dataset was used.

Dataset Size:

418 rows

Problem Observed:

Produced unrealistic evaluation scores.

Initial Results:

R² = 1.00

MSE ≈ 0

Investigation Process:

* Verified correlation matrix
* Checked feature relationships
* Compared dataset structure
* Identified incorrect dataset usage

---

### Resolution

Downloaded and used the correct Titanic Train Dataset.

Correct Dataset:

Rows: 891

Retrained the models.

---

## Model Training

Models Implemented:

### Linear Regression

Results:

Mean Squared Error:

0.136

Mean Absolute Error:

0.284

R² Score:

0.440

---

### Decision Tree

Results:

Mean Squared Error:

0.204

Mean Absolute Error:

0.220

R² Score:

0.160

---

## Model Comparison

Performance Summary:

Linear Regression performed better overall.

Reason:

* Lower Mean Squared Error
* Higher R² Score

Decision Tree achieved lower MAE but weaker overall prediction performance.

Selected Model for Deployment:

Decision Tree

Reason:

Used to build interactive survival prediction web application.

---

## Visualization

Generated Screenshots:

* correlation_heatmap.png
* actual_vs_predicted.png
* model_comparison.png

Purpose:

Visualize relationships and compare model performance.

---

## Web Application Development

A Flask-based web application was developed.

Implemented Components:

* app.py
* HTML User Interface
* CSS Styling
* Browser-based prediction system

User Workflow:

Passenger Input

↓

Feature Processing

↓

Decision Tree Model

↓

Survival Prediction

Features:

* Passenger detail input form
* Browser prediction
* Interactive UI
* Real-time output

---

## Generated Outputs

Reports:

* project_report.md

Models:

* Linear_Regression.pkl
* decision_tree.pkl

Screenshots:

* correlation_heatmap.png
* actual_vs_predicted.png
* model_comparison.png
* prediction_result.png

---

## Conclusion

Successfully completed:

* Data Cleaning
* Feature Engineering
* Feature Encoding
* Feature Scaling
* Supervised Learning
* Model Evaluation
* Visualization
* Web Application Development

Final Outcome:

Passenger survival prediction was successfully implemented using supervised learning and deployed through a browser-based web application.
