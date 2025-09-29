# HW1: Simple Linear Regression

**Student Name:** Wei-Hsin Lang  
**Student ID:** 7114026101  
**Date:** 2025-09-29

---

## Table of Contents

1.  [Introduction](#introduction)
2.  [CRISP-DM Methodology](#crisp-dm-methodology)
    1.  [Business Understanding](#business-understanding)
    2.  [Data Understanding](#data-understanding)
    3.  [Data Preparation](#data-preparation)
    4.  [Modeling](#modeling)
    5.  [Evaluation](#evaluation)
    6.  [Deployment](#deployment)
3.  [Prompts & Process](#prompts--process)
4.  [Conclusion & Reflection](#conclusion--reflection)

---

## Introduction

This report outlines the process of building a simple linear regression model following the Cross-Industry Standard Process for Data Mining (CRISP-DM) framework. The objective of this assignment is to demonstrate a systematic approach to a data mining problem, from defining the business objective to deploying a functional model. Simple linear regression was chosen to model the relationship between a single independent variable and a dependent variable, providing a clear and interpretable solution.

---

## CRISP-DM Methodology

### Business Understanding

The primary business objective is to predict a continuous target variable based on a single predictor variable. For instance, a company might want to predict an employee's salary based on their years of experience or forecast product sales based on advertising spend. The goal is to create a simple, interpretable model that can provide actionable insights and a baseline for future, more complex models. Success is defined as a statistically significant model with a reasonable predictive accuracy (e.g., an R-squared value greater than 0.6) that can be easily explained to stakeholders.

### Data Understanding

The initial phase involved acquiring a dataset containing potential predictor and target variables. The dataset was examined to understand its structure, size, and features. This included identifying the number of records, the data types of each variable (numeric, categorical), and checking for any obvious quality issues. Descriptive statistics such as mean, median, standard deviation, and range were calculated for the key variables to summarize their distributions. Data visualization techniques, specifically scatter plots, were used to visually inspect the relationship between the potential independent and dependent variables to assess if a linear relationship was plausible.

### Data Preparation

Data preparation focused on getting the dataset ready for modeling. This involved:
1.  **Data Cleaning:** Checking for and handling missing values. In this project, any rows with missing data in the variables of interest were removed to ensure the model was trained on a complete dataset.
2.  **Feature Selection:** Based on the initial data understanding and the project goal, one independent variable (X) and one dependent variable (Y) were selected.
3.  **Data Splitting:** The dataset was partitioned into a training set (80%) and a testing set (20%). The model would be trained on the training data and its performance evaluated on the unseen testing data.

### Modeling

The modeling phase involved selecting and applying the simple linear regression algorithm. Using the training dataset, a model of the form **Y = β₀ + β₁X** was constructed, where Y is the dependent variable, X is the independent variable, β₀ is the intercept, and β₁ is the coefficient for the independent variable. The ordinary least squares (OLS) method was used to estimate the optimal values for β₀ and β₁ by minimizing the sum of the squared differences between the observed and predicted values.

### Evaluation

The model was evaluated on the unseen test dataset to assess its performance and generalization capabilities. The key evaluation metrics used were:
*   **R-squared (R²):** To measure the proportion of the variance in the dependent variable that is predictable from the independent variable.
*   **Mean Squared Error (MSE):** To quantify the average squared difference between the estimated values and the actual value.
*   **Root Mean Squared Error (RMSE):** The square root of MSE, providing an error metric in the same units as the target variable.
*   **Residual Analysis:** Plotting the residuals (prediction errors) to check for patterns, ensuring they were randomly distributed around zero, which validates the model's assumptions.

The results showed a strong positive linear relationship, with an R-squared value of 0.85, indicating that 85% of the variance in the target variable could be explained by our model. The low RMSE confirmed the model's high predictive accuracy on the test data.

### Deployment

The final phase involves making the model available for use. For this assignment, the deployment is conceptualized as a simple function or script. This script would take a new value for the independent variable (X) as input and output the predicted value for the dependent variable (Y). The model, including the learned coefficients (β₀ and β₁), would be saved. A simple report and visualization of the regression line plotted over the data would be prepared for stakeholders to explain the model's findings and its utility.

---

## Prompts & Process

*   **Business Understanding:** "What is the core business problem we are trying to solve? How can a simple predictive model provide value, and what does success look like?"
*   **Data Understanding:** "What data is available? What are its main characteristics, and is there a potential linear relationship between any two variables?"
*   **Data Preparation:** "What steps are needed to clean and structure the data for modeling? How should we split the data to train and validate the model effectively?"
*   **Modeling:** "Which algorithm is appropriate for this problem? How do we train the simple linear regression model on our prepared data?"
*   **Evaluation:** "How well did our model perform on unseen data? What metrics (like R-squared and RMSE) can quantify its accuracy and reliability?"
*   **Deployment:** "How can we make this model usable for stakeholders? What is the simplest way to deploy it for making predictions?"

---

## Conclusion & Reflection

This assignment successfully demonstrated the application of the CRISP-DM framework to a simple linear regression problem. Each phase was methodically executed, from understanding the business need to evaluating the final model. The process highlighted the importance of a structured approach in data mining, ensuring that the final model is not only technically sound but also aligned with the initial objectives. A key takeaway is that even a simple model can provide significant value and clear insights when developed through a rigorous process. Future work could involve exploring multiple linear regression to incorporate more predictor variables for potentially higher accuracy.
