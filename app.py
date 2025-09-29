import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# --- Sidebar for User Input ---
st.sidebar.header('Model Parameters')

a = st.sidebar.slider('Slope (a)', -10.0, 10.0, 2.0)
b = st.sidebar.slider('Intercept (b)', -10.0, 10.0, 5.0)
noise_level = st.sidebar.slider('Noise Level', 0.0, 10.0, 1.0)
n_points = st.sidebar.slider('Number of Points', 10, 200, 50)

# --- Data Generation ---
# Create a predictable sequence for x for consistency
x = np.linspace(-10, 10, n_points).reshape(-1, 1)
# Generate y based on the true line equation
true_y = a * x + b
# Add Gaussian noise
noise = np.random.normal(0, noise_level, x.shape)
noisy_y = true_y + noise

# --- Model Fitting ---
# Create and fit the linear regression model
model = LinearRegression()
model.fit(x, noisy_y)

# Get model predictions
y_pred = model.predict(x)

# Extract estimated parameters
estimated_a = model.coef_[0][0]
estimated_b = model.intercept_[0]

# Calculate evaluation metrics
mse = mean_squared_error(noisy_y, y_pred)
r2 = r2_score(noisy_y, y_pred)

# --- Main App Display ---
st.title('Simple Linear Regression Explorer')

st.header('Model Performance')
col1, col2 = st.columns(2)
col1.metric("Estimated Slope", f"{estimated_a:.2f}")
col1.metric("Estimated Intercept", f"{estimated_b:.2f}")
col2.metric("Mean Squared Error (MSE)", f"{mse:.2f}")
col2.metric("R-squared (R2)", f"{r2:.2f}")


st.header('Data and Regression Lines')

# --- Plotting ---
fig, ax = plt.subplots()

# Scatter plot of the noisy data
ax.scatter(x, noisy_y, label='Noisy Data Points', alpha=0.7)

# Plot the true underlying line
ax.plot(x, true_y, color='green', linestyle='--', linewidth=2, label='True Line (y = ax + b)')

# Plot the fitted regression line
ax.plot(x, y_pred, color='red', linewidth=2, label='Fitted Line')

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_title('True vs. Fitted Regression Line')
ax.legend()
ax.grid(True)

# Display the plot in Streamlit
st.pyplot(fig)
