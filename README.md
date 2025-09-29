# HW1: Simple Linear Regression with CRISP-DM

## Project Summary

This project is an interactive Streamlit application that demonstrates the principles of simple linear regression. Users can manipulate model parameters, generate synthetic data, and visualize how a linear regression model fits the data in real-time. The project follows the CRISP-DM methodology for a structured approach.

For a detailed breakdown of the project lifecycle, please see the full report:
**[CRISP-DM Final Report](docs/final_report.md)**

## Features

*   **Interactive Sliders:** Adjust the true slope, intercept, noise level, and number of data points.
*   **Live Model Fitting:** Automatically fits a scikit-learn `LinearRegression` model as you change parameters.
*   **Performance Metrics:** Displays the estimated slope/intercept, Mean Squared Error (MSE), and R-squared value.
*   **Interactive Plot:** Visualizes the noisy data points, the true underlying line, and the model's fitted line.

## Quick Start

To run this application locally, follow these steps:

1.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the Streamlit app:**
    ```bash
    streamlit run app.py
    ```

## Deployed Application URL

*Paste your deployed app URL here once available.*

`[Your Streamlit App URL]`
