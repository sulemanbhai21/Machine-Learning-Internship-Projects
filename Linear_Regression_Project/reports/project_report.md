# Sales Prediction Using Simple Linear Regression – Project Report

## Project Title

Sales Prediction Using Simple Linear Regression and Flask Web Application

---

## 1. Objective

The objective of this project was to analyze the relationship between advertising budget and sales using Simple Linear Regression and build a model to predict future sales.

Additionally, a Flask-based web application was developed to provide browser-based sales prediction.

---

## 2. Dataset Information

Dataset Used:

Advertising Sales Dataset

Dataset Columns:

* TV Advertising Budget (₹)
* Radio Advertising Budget (₹)
* Newspaper Advertising Budget (₹)
* Sales (₹)

Target Variable:

Sales (₹)

Selected Input Feature:

TV Advertising Budget (₹)

---

## 3. Data Preprocessing

Performed preprocessing operations:

* Loaded dataset
* Verified dataset structure
* Checked data types
* Verified null values
* Verified duplicate records
* Removed unnecessary columns

Findings:

* No missing values
* No duplicate records

Result:

Dataset was ready for model training.

---

## 4. Exploratory Data Analysis (EDA)

Generated Visualizations:

### Sales Trend Analysis

Visualization:

Line Plot

Observation:

Sales values varied across observations.

---

### TV Advertising vs Sales

Visualization:

Scatter Plot

Observation:

Positive linear relationship identified.

Interpretation:

Higher TV advertising budgets generally resulted in increased sales.

---

## 5. Model Building

Algorithm Used:

Simple Linear Regression

Input Variable (X):

TV Advertising Budget (₹)

Target Variable (Y):

Sales (₹)

Dataset Split:

* Training Data → 80%
* Testing Data → 20%

---

## 6. Model Evaluation

Evaluation Metrics:

* R² Score
* MAE
* MSE
* RMSE

Results:

R² Score:

0.899

Mean Absolute Error:

137.79

Mean Squared Error:

28243.59

Root Mean Squared Error:

168.06

Interpretation:

The model achieved strong prediction performance and explained approximately 90% of sales variation.

---

## 7. Model Saving

Saved Model:

linear_regression.pkl

Purpose:

Reuse trained model without retraining.

---

## 8. Web Application Development

A Flask-based web application was created for interactive prediction.

Implemented Components:

* app.py
* HTML Interface
* CSS Styling
* Browser Prediction System

User Inputs:

* TV Budget
* Radio Budget
* Newspaper Budget

Output:

Predicted Sales

Workflow:

User Input

↓

Flask Application

↓

Linear Regression Model

↓

Sales Prediction

---

## 9. Generated Outputs

Models:

* linear_regression.pkl

Reports:

* project_report.md

Screenshots:

* home_page.png
* input_page.png
* prediction_result.png
* sales_vs_tv.png

---

## 10. Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn
* Flask
* Joblib

---

## 11. Conclusion

Successfully implemented sales prediction using Simple Linear Regression.

Completed:

* Data preprocessing
* Exploratory Data Analysis
* Model training
* Model evaluation
* Model saving
* Web application development

Final Outcome:

The model successfully predicted future sales using advertising expenditure and was deployed through a browser-based interface.

---

## 12. Future Improvements

Possible improvements:

* Multiple Linear Regression
* Advanced feature selection
* Hyperparameter tuning
* Streamlit deployment
* Cloud deployment
