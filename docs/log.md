# Development Log: HW1 - Simple Linear Regression App

This log tracks the key development stages and decisions made throughout the project.

---

### **Session 1: Project Scoping & Core Logic (2025-09-26)**

*   **Objective:** Understand the assignment requirements and build the core regression logic.
*   **Actions:**
    *   Reviewed assignment: requirements are to build an interactive linear regression demo and document the process using CRISP-DM.
    *   Decided on using `scikit-learn` for the `LinearRegression` model due to its simplicity and robustness.
    *   Designed the synthetic data generation function: `y = a*x + b + noise`.
    *   Wrote a basic Python script to generate data, fit the model, and print the estimated coefficients to the console. Confirmed the core logic was working as expected.

---

### **Session 2: Building the Streamlit UI (2025-09-27)**

*   **Objective:** Create an interactive user interface using Streamlit.
*   **Actions:**
    *   Integrated the core logic into a Streamlit app structure (`app.py`).
    *   Added sidebar sliders for `slope (a)`, `intercept (b)`, `noise_level`, and `n_points` to allow for user interaction.
    *   Hooked up the sliders to the data generation function so the dataset updates in real-time.
    *   Added placeholder text to display the model results.

---

### **Session 3: Visualization & Metrics (2025-09-28)**

*   **Objective:** Visualize the results and display key evaluation metrics.
*   **Actions:**
    *   Integrated `matplotlib` to create a plot within the Streamlit app.
    *   Plotted the generated noisy data points (scatter plot).
    *   Overlaid the "true" line (using `a` and `b` from sliders) and the "fitted" line from the model's predictions.
    *   Calculated Mean Squared Error (`MSE`) and R-squared (`R2`) using `scikit-learn.metrics`.
    *   Displayed the metrics in the Streamlit app using `st.metric` for a clean presentation.
    *   Tested the app to ensure the plot and metrics updated correctly when sliders were adjusted.

---

### **Session 4: Documentation & Deployment Prep (2025-09-29)**

*   **Objective:** Complete all required documentation and prepare for deployment.
*   **Actions:**
    *   Wrote the full `CRISP-DM` report (`docs/final_report.md`), detailing each phase of the project.
    *   Created a `README.md` with a project summary, features, and quick start instructions.
    *   Created a `requirements.txt` file to list all project dependencies (`streamlit`, `numpy`, `matplotlib`, `scikit-learn`).
    *   Wrote a `DeployGuide.md` with clear, step-by-step instructions for deploying on both Replit and Streamlit Cloud.
    *   Finalized this development log (`log.md`).
    *   **Decision:** The project is now code-complete and fully documented. Ready for deployment.
