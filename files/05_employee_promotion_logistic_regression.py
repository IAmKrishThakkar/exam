"""Practical 5: Employee Promotion Prediction using Logistic Regression."""

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

# Sample Dataset: Work Experience (Years) vs Promoted (1/0)
data = {
    "Work_Experience": [
        1.2, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5,
        5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0,
    ],
    "Promoted": [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1],
}
df_promo = pd.DataFrame(data)

X = df_promo[["Work_Experience"]]
y = df_promo["Promoted"]

# Fit Logistic Regression Model (Sigmoid activation)
model_promo = LogisticRegression()
model_promo.fit(X, y)

w = model_promo.coef_[0][0]
b = model_promo.intercept_[0]
decision_boundary = -b / w

# Compute Predicted Probabilities & Predictions (0.5 threshold)
df_promo["Pred_Prob"] = model_promo.predict_proba(X)[:, 1]
df_promo["Pred_Class"] = (df_promo["Pred_Prob"] >= 0.5).astype(int)

print("=== LOGISTIC REGRESSION MODEL PARAMETERS ===")
print(f"Weight (w): {w:.4f}")
print(f"Intercept (b): {b:.4f}")
print(
    f"Decision Boundary (Experience threshold for 50% probability): "
    f"{decision_boundary:.2f} years"
)

print("\n=== SAMPLE PREDICTION TABLE ===")
print(
    df_promo[["Work_Experience", "Promoted", "Pred_Prob", "Pred_Class"]].to_string(
        index=False
    )
)
