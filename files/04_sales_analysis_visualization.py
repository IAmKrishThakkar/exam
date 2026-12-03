"""Practical 4: Sales Data Analysis & Visualization using Pandas, Matplotlib & Seaborn."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Load sales dataset
df_sales = pd.read_csv("sales_data.csv")

# Data Transformation: TotalAmount
df_sales["TotalAmount"] = (
    df_sales["Quantity"] * df_sales["Unit_Price"] * (1 - df_sales["Discount"] / 100)
)

# Query 1: Region with highest total sales
region_sales = (
    df_sales.groupby("Region")["TotalAmount"].sum().sort_values(ascending=False)
)
top_region = region_sales.index[0]
top_region_val = region_sales.iloc[0]

# Query 2: Total revenue from Electronics
elec_revenue = df_sales[df_sales["Category"] == "Electronics"]["TotalAmount"].sum()

# Query 3: Single invoice with highest quantity purchase
top_qty_row = df_sales.loc[df_sales["Quantity"].idxmax()]

print("=== SALES DATA ANALYSIS RESULTS ===")
print(f"1. Region with Highest Total Sales: {top_region} (${top_region_val:,.2f})")
print(f"2. Total Revenue from Electronics: ${elec_revenue:,.2f}")
print("3. Highest Quantity Single Order:")
print(f"   - Order ID: {top_qty_row['Order_ID']}")
print(f"   - Customer Type: {top_qty_row['Customer_Type']}")
print(f"   - Product: {top_qty_row['Product']}")
print(f"   - Quantity: {int(top_qty_row['Quantity'])} units")
print(f"   - Total Order Value: ${top_qty_row['TotalAmount']:,.2f}")

# Visualizations using Matplotlib & Seaborn
category_sales = (
    df_sales.groupby("Category")["TotalAmount"].sum().sort_values(ascending=False)
)

fig, axes = plt.subplots(1, 2, figsize=(12, 4))
sns.barplot(x=region_sales.index, y=region_sales.values, ax=axes[0], color="steelblue")
axes[0].set_title("Total Sales by Region")
axes[0].set_xlabel("Region")
axes[0].set_ylabel("Total Sales ($)")

sns.barplot(
    x=category_sales.index, y=category_sales.values, ax=axes[1], color="seagreen"
)
axes[1].set_title("Total Revenue by Category")
axes[1].set_xlabel("Category")
axes[1].set_ylabel("Total Revenue ($)")

plt.tight_layout()
plt.show()
