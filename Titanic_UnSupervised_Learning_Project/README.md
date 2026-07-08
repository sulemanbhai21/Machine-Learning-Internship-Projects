# Titanic Unsupervised Learning Project

## Overview

This project applies unsupervised machine learning techniques on the Titanic dataset to discover hidden passenger patterns and visualize relationships between passenger groups.

The project uses clustering and dimensionality reduction techniques to identify similarities among passengers and generate meaningful visual insights.

Algorithms Used:

* K-Means Clustering
* Principal Component Analysis (PCA)

Additionally, a Flask-based web application was developed to interact with the clustering model.

---

## Dataset

Dataset Used:

Titanic Train Dataset

Dataset Size:

* Rows: 891
* Columns: 12

---

## Project Structure

Titanic_Unsupervised_Learning_Project/

app.py

dataset/

models/
├── kmeans.pkl
├── pca.pkl

templates/
├── index.html
├── result.html

static/
├── style.css

notebooks/

reports/
├── project_report.md

screenshots/
├── pca_clusters.png
├── home_page.png
├── cluster_result.png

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

The cleaned Titanic dataset from the previous project was reused.

Processing Steps:

### Data Cleaning

* Filled missing Age values using Median
* Filled missing Embarked values using Mode
* Removed Cabin column

### Feature Engineering

Created:

* FamilySize
* Title

Formula:

FamilySize = SibSp + Parch + 1

### Feature Encoding

Sex:

* male → 0
* female → 1

Embarked:

* C → 0
* Q → 1
* S → 2

### Feature Scaling

Applied StandardScaler on:

* Age
* Fare
* FamilySize

Purpose:

Ensure equal contribution of features during clustering.

---

## Machine Learning Implementation

### K-Means Clustering

Purpose:

Group passengers with similar characteristics.

Number of Clusters:

K = 3

Cluster Distribution:

* Cluster 0 → 55 Passengers
* Cluster 1 → 199 Passengers
* Cluster 2 → 637 Passengers

---

### Principal Component Analysis (PCA)

Purpose:

Reduce dimensions and enable visualization.

Generated Components:

* PCA1
* PCA2

Benefits:

* Reduced complexity
* Improved visualization
* Preserved important information

---

## Cluster Insights

### Cluster 0

Characteristics:

* Younger passengers
* Larger family groups
* Higher fare values

---

### Cluster 1

Characteristics:

* Mostly female passengers
* Higher survival tendency

---

### Cluster 2

Characteristics:

* Largest passenger segment
* Lower fare passengers

---

## Web Application

A Flask web interface was developed for interactive cluster prediction.

Features:

* User-friendly UI
* Passenger input form
* Cluster prediction output
* Browser-based interaction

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

* kmeans.pkl
* pca.pkl

Reports:

* cluster_results.csv
* cluster_summary.csv
* project_report.md

Screenshots:

* pca_clusters.png
* home_page.png
* cluster_result.png

---

## Project Workflow

Raw Dataset

↓

Data Cleaning

↓

Feature Engineering

↓

Feature Scaling

↓

K-Means Clustering

↓

PCA

↓

Visualization

↓

Web Application

---

## Conclusion

Successfully implemented unsupervised machine learning on the Titanic dataset.

Completed:

* Data preprocessing
* Feature engineering
* K-Means clustering
* PCA dimensionality reduction
* Visualization
* Web application integration

Final Outcome:

Passenger groups were successfully identified, visualized, and explored through an interactive clustering web application.
