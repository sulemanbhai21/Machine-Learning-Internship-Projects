# Sales Prediction Using Simple Linear Regression

## Overview

This project uses Simple Linear Regression to study the relationship between advertising expenditure and product sales.

The model predicts future sales based on advertisement budget and provides prediction through a Flask-based web application.

Workflow:

* Data Preprocessing
* Exploratory Data Analysis (EDA)
* Model Training
* Model Evaluation
* Model Saving
* Web Application Deployment

---

## Objective

To analyze how advertising affects sales and build a machine learning model that predicts future sales.

---

## Dataset

Dataset Used:

Advertising Sales Dataset

Dataset Columns:

* ID
* TV Ad Budget (₹)
* Radio Ad Budget (₹)
* Newspaper Ad Budget (₹)
* Sales (₹)

Selected Variables:

Input Variables:

* TV Ad Budget (₹)
* Radio Ad Budget (₹)
* Newspaper Ad Budget (₹)

Target Variable:

* Sales (₹)

---

## Project Structure

Linear_Regression_Project/

app.py

dataset/
├── Advertising.csv

models/
├── linear_regression.pkl

templates/
├── index.html
├── result.html

static/
├── style.css

notebooks/
├── linear_regression.ipynb

reports/
├── project_report.md
├── predictions.csv

screenshots/
├── sales_line_plot.png
├── scatter_plot.png
├── home_page.png
├── prediction_result.png

README.md

requirements.txt

---

## Workflow

1. Import libraries
2. Load dataset
3. Explore dataset
4. Remove unnecessary columns
5. Visualize data
6. Split training and testing data
7. Train Linear Regression model
8. Generate predictions
9. Evaluate performance
10. Save model
11. Build Flask web application

---

## Exploratory Data Analysis

Generated Visualizations:

### Sales Trend

Visualization:

Line Plot

Observation:

Sales values varied across records.

---

### Advertising vs Sales

Visualization:

Scatter Plot

Observation:

A positive relationship was identified between advertising budget and sales.

Interpretation:

Higher advertisement expenditure generally resulted in increased sales.

---

## Model Training

Algorithm Used:

Simple Linear Regression

Training Split:

80%

Testing Split:

20%

---

## Model Evaluation

Evaluation Metrics:

R² Score:

0.8994

Mean Absolute Error:

137.79

Mean Squared Error:

28243.59

Root Mean Squared Error:

168.06

Interpretation:

The model explained approximately 90% of sales variation.

Average prediction error remained low.

---

## Web Application

A Flask-based web application was developed.

Features:

* Browser-based input
* Interactive UI
* Real-time prediction
* User-friendly interface

Inputs:

* TV Budget
* Radio Budget
* Newspaper Budget

Output:

Predicted Sales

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

* linear_regression.pkl

Reports:

* project_report.md
* predictions.csv

Screenshots:

* sales_line_plot.png
* scatter_plot.png
* home_page.png
* prediction_result.png

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn
* Flask
* Joblib
* Jupyter Notebook

---

## Conclusion

Successfully implemented Sales Prediction using Simple Linear Regression.

Completed:

* Data preprocessing
* Visualization
* Model training
* Model evaluation
* Model deployment

Final Outcome:

The trained model successfully predicts sales using advertisement spending and delivers results through a browser-based web application.

---

## Author

Name: Shaik Suleman

Field: Artificial Intelligence and Machine Learning (AIML)
