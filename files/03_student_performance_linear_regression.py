"""Practical 3: Multiple Linear Regression for Student Performance Prediction."""

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

# Load dataset
df = pd.read_csv("student_performance.csv")

# Feature selection & target
features = [
    "Study_Hours",
    "Attendance",
    "Assignment_Marks",
    "Internal_Marks",
    "Previous_Sem_Marks",
]
X = df[features]
y = df["Final_Marks"]

# 80-20 Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

# Fit OLS Linear Regression
model = LinearRegression()
model.fit(X_train, y_train)

# Predictions & Metrics
y_pred = model.predict(X_test)
r2 = r2_score(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
rss = np.sum((y_test - y_pred) ** 2)

print("=== MULTIPLE LINEAR REGRESSION RESULTS ===")
print(f"Intercept (b): {model.intercept_:.4f}")
print("Coefficients (m):")
for feat, coef in zip(features, model.coef_):
    print(f"  - {feat}: {coef:.4f}")

print("\n=== MODEL EVALUATION METRICS ===")
print(f"R-squared (R2): {r2:.4f} ({r2 * 100:.2f}%)")
print(f"Mean Squared Error (MSE): {mse:.4f}")
print(f"Root Mean Squared Error (RMSE): {rmse:.4f}")
print(f"Residual Sum of Squares (RSS): {rss:.4f}")
