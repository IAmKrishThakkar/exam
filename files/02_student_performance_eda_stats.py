"""Practical 2: Automated EDA & Statistical Relationship Analysis (student_performance.csv)."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Load Student Performance Dataset
df_student = pd.read_csv("student_performance.csv")

print("=== AUTOMATED EDA SUMMARY ===")
print(f"Shape: {df_student.shape}")
print("\nMissing Values:")
print(df_student.isnull().sum())
print("\nSummary Statistics:")
print(df_student.describe().round(2))

# Select numerical columns for statistical analysis
num_cols = [
    "Study_Hours",
    "Attendance",
    "Assignment_Marks",
    "Internal_Marks",
    "Previous_Sem_Marks",
    "Final_Marks",
]
df_num = df_student[num_cols]

# Covariance Matrix
cov_matrix = df_num.cov()
print("\n=== COVARIANCE MATRIX ===")
print(cov_matrix.round(2))

# Correlation Matrix
corr_matrix = df_num.corr()
print("\n=== CORRELATION MATRIX ===")
print(corr_matrix.round(4))

# Identify statistical relationships with Final_Marks
corr_final = corr_matrix["Final_Marks"].sort_values(ascending=False)
print("\n=== CORRELATION WITH FINAL MARKS ===")
print(corr_final.round(4))

predictors_corr = corr_final.drop("Final_Marks")
strongest_col = predictors_corr.idxmax()
weakest_col = predictors_corr.abs().idxmin()

# Find highest correlated pair among independent variables
feat_corr = corr_matrix.drop(index="Final_Marks", columns="Final_Marks").abs()
for col in feat_corr.columns:
    feat_corr.loc[col, col] = 0.0
pair = feat_corr.stack().idxmax()
pair_r = corr_matrix.loc[pair[0], pair[1]]

print("\n=== STATISTICAL INTERPRETATION ===")
print(
    f"1. Strongest Positive Correlation with Final_Marks: "
    f"{strongest_col} (r = {predictors_corr[strongest_col]:+.4f})"
)
print(
    f"2. Weakest Correlation with Final_Marks: "
    f"{weakest_col} (r = {predictors_corr[weakest_col]:+.4f})"
)
print(
    f"3. Highest Correlated Independent Variables: "
    f"{pair[0]} & {pair[1]} (r = {pair_r:+.4f})"
)

# Plot correlation heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".4f", linewidths=0.5)
plt.title("Correlation Heatmap - Student Performance")
plt.tight_layout()
plt.show()
