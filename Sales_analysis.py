
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load the dataset from the project folder
folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "SampleSuperstore.csv")

df = pd.read_csv(file_path)

# Display project title
print("=" * 45)
print("       SALES DATA ANALYSIS PROJECT")
print("=" * 45)

# Display first five records
print("\n1. FIRST FIVE RECORDS")
print(df.head())

# Dataset details
print("\n2. DATASET INFORMATION")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

# Sales summary
print("\n3. SALES SUMMARY")
print("Total Sales:", round(df["Sales"].sum(), 2))
print("Total Profit:", round(df["Profit"].sum(), 2))
print("Average Sales:", round(df["Sales"].mean(), 2))
print("Total Quantity:", df["Quantity"].sum())

# Category-wise sales
print("\n4. CATEGORY-WISE SALES")
category_sales = df.groupby("Category")["Sales"].sum()
print(category_sales)

# Region-wise profit
print("\n5. REGION-WISE PROFIT")
region_profit = df.groupby("Region")["Profit"].sum()
print(region_profit)

# Best-selling category
print("\n6. BEST-SELLING CATEGORY")
print(category_sales.idxmax())

# Sales chart
plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig(os.path.join(folder, "sales_chart.png"))
plt.show()

# Profit chart
plt.figure(figsize=(8, 5))
region_profit.plot(kind="bar")
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")
plt.tight_layout()
plt.savefig(os.path.join(folder, "profit_chart.png"))
plt.show()

print("\n" + "=" * 45)
print("PROJECT COMPLETED SUCCESSFULLY!")
print("=" * 45)
