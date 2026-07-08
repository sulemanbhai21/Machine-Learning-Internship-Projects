# Titanic Data Cleaning and Feature Engineering Project

## Project Overview

This project focuses on performing Data Cleaning and Feature Engineering on the Titanic dataset.

The goal is to prepare raw passenger data into a clean and machine-learning-ready dataset.

---

## Objective

* Handle missing values
* Check duplicate records
* Verify and maintain correct data types
* Create useful features
* Convert categorical variables into numerical form
* Apply feature scaling

---

## Dataset Information

Dataset: Titanic Dataset

Total Records: 891

Columns:

* PassengerId
* Survived
* Pclass
* Name
* Sex
* Age
* SibSp
* Parch
* Ticket
* Fare
* Embarked

---

## Project Structure

Titanic_Data_Cleaning_Project/

dataset/

├── train.csv

└── cleaned_titanic.csv

notebooks/

reports/

├── project_report.md

screenshots/

README.md

---

## Data Cleaning Steps

### Missing Values

Handled using:

* Age → Median
* Embarked → Mode

### Duplicate Checking

* No duplicate rows found

### Data Type Validation

* Verified all columns
* Retained Age and Fare as float values

---

## Feature Engineering

Created New Features:

### FamilySize

Formula:

FamilySize = SibSp + Parch + 1

### Title Extraction

Extracted titles from passenger names.

Examples:

* Mr
* Mrs
* Miss

---

## Categorical Encoding

Converted:

Sex:

* male → 0
* female → 1

Embarked:

* S → 0
* C → 1
* Q → 2

---

## Feature Scaling

Applied StandardScaler to:

* Age
* Fare
* FamilySize

Interpretation:

* Positive → Above average
* Negative → Below average
* Near 0 → Around average

---

## Final Output

Generated:

cleaned_titanic.csv

Stored inside:

dataset/

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Jupyter Notebook

---

## Conclusion

Data cleaning and feature engineering were successfully completed.

The final dataset is cleaned, transformed, encoded, and scaled, making it suitable for machine learning and further analysis.
