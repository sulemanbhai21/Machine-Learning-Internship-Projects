# Titanic Unsupervised Learning Project Report

## Project Title

Titanic Passenger Segmentation using K-Means Clustering and Principal Component Analysis (PCA)

---

## Objective

The objective of this project was to apply unsupervised machine learning techniques on the Titanic dataset to identify hidden passenger groups and reduce data dimensions for visualization and analysis.

Algorithms Used:

* K-Means Clustering
* Principal Component Analysis (PCA)

---

## Dataset Information

Dataset: Titanic Train Dataset

Total Records: 891

Total Features: 12

Project Type:

Unsupervised Machine Learning

---

## Data Preprocessing

The cleaned Titanic dataset generated in the previous Data Cleaning project was reused.

Preprocessing steps performed:

* Missing value handling
* Duplicate value checking
* Feature engineering
* Feature encoding
* Feature scaling

### Missing Value Handling

Age:
Filled using Median value.

Embarked:
Filled using Mode value.

Cabin:
Removed because of excessive missing values.

---

## Feature Engineering

Additional features were created to improve clustering performance.

### FamilySize

Formula:

FamilySize = SibSp + Parch + 1

Purpose:

Represents total family members travelling together including the passenger.

---

### Title Extraction

Passenger titles were extracted from Name.

Examples:

* Mr
* Mrs
* Miss
* Master

Titles were converted into numerical format for model processing.

---

## Feature Scaling

StandardScaler was applied on selected numerical features:

* Age
* Fare
* FamilySize

Reason:

Feature scaling prevents variables with larger values from dominating clustering results.

---

## K-Means Clustering

K-Means clustering was used to group passengers based on similar characteristics.

Number of Clusters:

K = 3

Cluster Distribution:

Cluster 0 → 55 Passengers

Cluster 1 → 199 Passengers

Cluster 2 → 637 Passengers

---

## Cluster Analysis

### Cluster 0

Characteristics:

* Younger passengers
* Larger family groups
* Higher ticket fares
* Lower survival tendency

Observation:

Passengers in this cluster generally travelled with larger families.

---

### Cluster 1

Characteristics:

* Mostly female passengers
* Smaller family groups
* Higher survival tendency

Observation:

This cluster represented passengers with stronger survival characteristics.

---

### Cluster 2

Characteristics:

* Mostly male passengers
* Lower ticket fares
* Largest passenger population

Observation:

This cluster represented the majority passenger segment.

---

## Principal Component Analysis (PCA)

PCA was applied after clustering.

Purpose:

* Reduce dimensionality
* Preserve important information
* Enable visualization

Original Dimensions:

Multiple passenger features

Reduced Dimensions:

2 Principal Components

Generated Components:

* PCA1
* PCA2

---

## Visualization

Generated Visualizations:

* pca_clusters.png

Purpose:

Visualize passenger groups after dimensionality reduction.

---

## Web Application Integration

A Flask-based web application was developed to interact with the clustering model.

Implemented Components:

* app.py
* HTML User Interface
* CSS Styling
* Cluster Prediction Interface

Users can:

* Enter passenger details
* Submit data through browser
* Receive passenger cluster prediction

---

## Results

Project Outcomes:

* Successfully identified hidden passenger groups.
* Reduced dimensionality using PCA.
* Generated cluster visualizations.
* Built a browser-based prediction interface.

Cluster Summary:

Cluster 1 showed stronger survival characteristics.

Cluster 2 represented the largest passenger segment.

---

## Conclusion

Successfully implemented unsupervised machine learning techniques on the Titanic dataset.

Completed Tasks:

* Data preprocessing
* Feature engineering
* K-Means clustering
* PCA dimensionality reduction
* Cluster interpretation
* Visualization
* Web application integration

Final Outcome:

Passenger groups were successfully identified and visualized using K-Means Clustering and PCA through an interactive web application.
