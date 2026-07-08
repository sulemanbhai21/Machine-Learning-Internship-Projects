# Titanic Dataset – Data Cleaning and Feature Engineering Report

## 1. Project Objective

The objective of this project is to perform Data Cleaning and Feature Engineering on the Titanic dataset to prepare clean and structured data for machine learning applications.

---

## 2. Dataset Information

Dataset Name: Titanic Dataset

Total Records: 418

Features Used:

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

## 3. Data Loading and Exploration

The dataset was loaded using Pandas and explored to understand:

* Dataset dimensions
* Data types
* Missing values
* Duplicate records

Methods Used:

* head()
* shape
* info()
* describe()
* isnull().sum()

---

## 4. Data Cleaning

### Missing Value Handling

Missing values were identified and handled using suitable methods.

Actions performed:

* Age → Filled using Median
* Embarked → Filled using Mode

Reason:

Median reduces the effect of extreme values and preserves data quality.

---

### Duplicate Checking

Duplicate rows were checked.

Result:

* No duplicate records found.

---

### Data Type Verification

Data types were verified.

Observations:

* Age remained float64
* Fare remained float64
* Numeric columns retained original format

No datatype conversion was required.

---

## 5. Feature Engineering

Additional useful features were created.

### FamilySize

Created using:

FamilySize = SibSp + Parch + 1

Purpose:

To represent the total number of family members travelling together.

---

### Title Extraction

Passenger titles were extracted from the Name column.

Examples:

* Mr
* Mrs
* Miss

Purpose:

To provide additional passenger information.

---

### Categorical Encoding

Converted categorical variables into numerical format.

Encoding performed:

Sex:

* male → 0
* female → 1

Embarked:

* S → 0
* C → 1
* Q → 2

Purpose:

Machine learning algorithms require numerical input.

---

## 6. Feature Scaling

Feature scaling was applied using StandardScaler.

Scaled Columns:

* Age
* Fare
* FamilySize

Interpretation:

* Positive values → Above average
* Negative values → Below average
* Values near zero → Around average

---

## 7. Final Output

Generated File:

cleaned_titanic.csv

Stored inside:

dataset/

---

## 8. Conclusion

Data cleaning and feature engineering were successfully completed on the Titanic dataset.

The dataset is now cleaned, transformed, encoded, and scaled, making it suitable for machine learning model development and further analysis.
