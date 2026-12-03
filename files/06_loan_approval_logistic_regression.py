"""Practical 6: Binary Classification for Loan Approval Prediction using Logistic Regression."""

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix

# Dataset
income = np.array([15, 18, 20, 22, 25, 28, 30, 35, 40, 45]).reshape(-1, 1)
loan_approved = np.array([0, 0, 0, 0, 1, 1, 1, 1, 1, 1])

# Fit Logistic Regression Model
model_loan = LogisticRegression()
model_loan.fit(income, loan_approved)

w = model_loan.coef_[0][0]
b = model_loan.intercept_[0]
decision_boundary = -b / w

probs = model_loan.predict_proba(income)[:, 1]
preds = model_loan.predict(income)

acc = accuracy_score(loan_approved, preds)
cm = confusion_matrix(loan_approved, preds)

print("=== LOAN APPROVAL MODEL PARAMETERS ===")
print(f"Weight (w): {w:.4f}")
print(f"Intercept (b): {b:.4f}")
print(f"Decision Boundary (Income threshold): ${decision_boundary:.2f}k")
print(f"Model Accuracy: {acc * 100:.2f}%")

print("\n=== PREDICTED PROBABILITIES & CLASSIFICATION ===")
df_res = pd.DataFrame(
    {
        "Monthly_Income ($k)": income.flatten(),
        "Actual_Status": loan_approved,
        "Predicted_Prob": probs.round(4),
        "Predicted_Class": preds,
    }
)
print(df_res.to_string(index=False))

print("\n=== CONFUSION MATRIX ===")
print("                    Pred Rejected (0)  Pred Approved (1)")
print(f"Actual Rejected (0)        {cm[0, 0]}                  {cm[0, 1]}")
print(f"Actual Approved (1)        {cm[1, 0]}                  {cm[1, 1]}")
