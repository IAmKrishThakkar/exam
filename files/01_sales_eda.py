"""Practical 1: Exploratory Data Analysis (EDA) on Sales Dataset (sales_data.csv)."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Task 1 & 2: Load data, inspect, and parse Date column
df_sales = pd.read_csv("sales_data.csv")
df_sales["Date"] = pd.to_datetime(df_sales["Date"])

print("=== DATASET INSPECTION ===")
print(f"Shape: {df_sales.shape}")
print(df_sales.head())

# Task 3 & 4: Variable types and missing values check
print("\n=== DATA TYPES & MISSING VALUES ===")
print(df_sales.dtypes)
print("\nMissing Values Count:")
print(df_sales.isnull().sum())

# Task 5: Handle missing values and recompute Sales
df_sales["Quantity"] = df_sales["Quantity"].fillna(df_sales["Quantity"].median())
df_sales["Unit_Price"] = df_sales["Unit_Price"].fillna(
    df_sales.groupby("Category")["Unit_Price"].transform("mean")
)
df_sales["Sales"] = (
    df_sales["Quantity"] * df_sales["Unit_Price"] * (1 - df_sales["Discount"] / 100)
)

# Task 6: Univariate analysis
print("\n=== UNIVARIATE ANALYSIS (Sales & Quantity) ===")
print(df_sales[["Sales", "Quantity"]].describe())

# Task 7: Bivariate analysis
print("\n=== BIVARIATE ANALYSIS (Mean Sales by Region & Category) ===")
print(df_sales.groupby(["Region", "Category"])["Sales"].mean().unstack())

# Task 8: Multivariate analysis
print("\n=== MULTIVARIATE ANALYSIS (Mean Sales by Region, Category & Customer_Type) ===")
print(
    df_sales.groupby(["Region", "Category", "Customer_Type"])["Sales"].mean().unstack()
)
print("\nNumeric Correlation Matrix:")
print(df_sales[["Quantity", "Unit_Price", "Discount", "Sales"]].corr().round(4))

# Task 9 & 10: IQR outlier detection and Winsorization capping
Q1 = df_sales["Sales"].quantile(0.25)
Q3 = df_sales["Sales"].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
outliers = df_sales[(df_sales["Sales"] < lower_bound) | (df_sales["Sales"] > upper_bound)]

print("\n=== OUTLIER DETECTION (IQR) ===")
print(f"Q1: {Q1:.2f}, Q3: {Q3:.2f}, IQR: {IQR:.2f}")
print(f"Outlier Bounds: [{lower_bound:.2f}, {upper_bound:.2f}]")
print(f"Number of Outliers Detected: {len(outliers)}")

df_sales["Sales_Capped"] = np.where(
    df_sales["Sales"] > upper_bound,
    upper_bound,
    np.where(df_sales["Sales"] < lower_bound, lower_bound, df_sales["Sales"]),
)
print("Outliers capped successfully using Winsorization.")

# Task 11: Sales distribution visualization
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
axes[0].hist(df_sales["Sales"], bins=20, color="steelblue", edgecolor="black")
axes[0].set_title("Sales Distribution (Original)")
axes[0].set_xlabel("Sales")
axes[0].set_ylabel("Frequency")

axes[1].boxplot([df_sales["Sales"], df_sales["Sales_Capped"]])
axes[1].set_xticks([1, 2])
axes[1].set_xticklabels(["Original Sales", "Capped Sales"])
axes[1].set_title("Sales Outliers Before vs After Winsorization")
axes[1].set_ylabel("Sales")

plt.tight_layout()
plt.show()
