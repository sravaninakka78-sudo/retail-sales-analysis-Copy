
import pandas as pd

print("RETAIL SALES DATA ANALYSIS")
print("--------------------------")

# Load dataset
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

# Display first five rows
print("\nFIRST FIVE ROWS:")
print(df.head())

# Dataset information
print("\nDATASET INFORMATION:")
df.info()

# Total Sales
print("\nTOTAL SALES:")
print(df["Sales"].sum())

# Total Profit
print("\nTOTAL PROFIT:")
print(df["Profit"].sum())

print("\nPROJECT EXECUTED SUCCESSFULLY!")

# STEP 6: DATA CLEANING

print("\n--- DATA CLEANING ---")

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Check dataset shape
print("\nDataset Rows and Columns:")
print(df.shape)

print("\nDATA CLEANING COMPLETED!")

import matplotlib.pyplot as plt

# STEP 7: DATA VISUALIZATION

# 1. Category-wise Sales
category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")

plt.title("Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# 2. Category-wise Profit
category_profit = df.groupby("Category")["Profit"].sum()

plt.figure(figsize=(8, 5))
category_profit.plot(kind="bar")

plt.title("Profit by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# 3. Monthly Sales Trend
df["Order Date"] = pd.to_datetime(df["Order Date"])

df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(12, 5))
monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

print("DATA VISUALIZATION COMPLETED!")

# STEP 8: BUSINESS INSIGHTS

print("\n===== BUSINESS INSIGHTS =====")

# 1. Category-wise Sales and Profit
category_report = df.groupby("Category").agg({
    "Sales": "sum",
    "Profit": "sum"
})

print("\nCATEGORY PERFORMANCE:")
print(category_report)

# 2. Best Selling Category
best_category = category_report["Sales"].idxmax()

print("\nHighest Sales Category:", best_category)

# 3. Best Performing Region
region_sales = df.groupby("Region")["Sales"].sum()

print("\nREGION-WISE SALES:")
print(region_sales)

best_region = region_sales.idxmax()

print("\nBest Performing Region:", best_region)

# 4. Top Selling Sub-Category
subcategory_sales = df.groupby("Sub-Category")["Sales"].sum()

top_subcategory = subcategory_sales.idxmax()

print("\nTop Selling Sub-Category:", top_subcategory)

# 5. Highest Sales Month
monthly_sales = df.groupby("Month")["Sales"].sum()

best_month = monthly_sales.idxmax()

print("\nHighest Sales Month:", best_month)

# 6. Save category report
category_report.to_csv("category_report.csv")

print("\nCategory report saved successfully!")

print("\nBUSINESS ANALYSIS COMPLETED!")
