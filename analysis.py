# =========================================================
# RetailPulse: E-Commerce Sales Analysis Project
# =========================================================

# Import Libraries
import pandas as pd
import matplotlib.pyplot as plt

# =========================================================
# LOAD DATASET
# =========================================================

df = pd.read_excel(
    r'C:\Users\WELCOME\Desktop\RetailPulse_Project\Excel_work\data.xlsx.xls'
)

# =========================================================
# DATA UNDERSTANDING
# =========================================================

print("========== FIRST 5 ROWS ==========")
print(df.head())

print("\n========== DATASET INFORMATION ==========")
print(df.info())

print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe())

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# =========================================================
# DATA PREPROCESSING
# =========================================================

# Convert Order Date into datetime format
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Create Month Column
df['Month'] = df['Order Date'].dt.month

# =========================================================
# MONTHLY SALES ANALYSIS
# =========================================================

monthly_sales = df.groupby('Month')['Sales'].sum()

print("\n========== MONTHLY SALES ANALYSIS ==========")
print(monthly_sales)

plt.figure(figsize=(8,5))

monthly_sales.plot(kind='line')

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

# Save Figure
plt.savefig(
    r'C:\Users\WELCOME\Desktop\RetailPulse_Project\Screenshots\monthly_sales_trend.png'
)

plt.show()

# =========================================================
# SALES BY REGION ANALYSIS
# =========================================================

region_sales = df.groupby('Region')['Sales'].sum()

print("\n========== SALES BY REGION ==========")
print(region_sales)

plt.figure(figsize=(8,5))

region_sales.plot(kind='bar')

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")

# Save Figure
plt.savefig(
    r'C:\Users\WELCOME\Desktop\RetailPulse_Project\Screenshots\sales_by_region.png'
)

plt.show()

# =========================================================
# PROFIT BY CATEGORY ANALYSIS
# =========================================================

category_profit = df.groupby('Category')['Profit'].sum()

print("\n========== PROFIT BY CATEGORY ==========")
print(category_profit)

plt.figure(figsize=(8,5))

category_profit.plot(kind='bar')

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")

# Save Figure
plt.savefig(
    r'C:\Users\WELCOME\Desktop\RetailPulse_Project\Screenshots\profit_by_category.png'
)

plt.show()

# =========================================================
# SEGMENT ANALYSIS
# =========================================================

segment_sales = df.groupby('Segment')['Sales'].sum()

print("\n========== SEGMENT ANALYSIS ==========")
print(segment_sales)

plt.figure(figsize=(8,5))

segment_sales.plot(kind='pie', autopct='%1.1f%%')

plt.title("Sales by Segment")
plt.ylabel("")

# Save Figure
plt.savefig(
    r'C:\Users\WELCOME\Desktop\RetailPulse_Project\Screenshots\segment_analysis.png'
)

plt.show()

# =========================================================
# TOP 10 PRODUCTS BY SALES
# =========================================================

top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)

print("\n========== TOP 10 PRODUCTS ==========")
print(top_products)

plt.figure(figsize=(10,6))

top_products.plot(kind='bar')

plt.title("Top 10 Products by Sales")
plt.xlabel("Product Name")
plt.ylabel("Sales")

# Save Figure
plt.savefig(
    r'C:\Users\WELCOME\Desktop\RetailPulse_Project\Screenshots\top_products.png'
)

plt.show()

# =========================================================
# DISCOUNT VS PROFIT ANALYSIS
# =========================================================

plt.figure(figsize=(8,5))

plt.scatter(df['Discount'], df['Profit'])

plt.title("Discount vs Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")

# Save Figure
plt.savefig(
    r'C:\Users\WELCOME\Desktop\RetailPulse_Project\Screenshots\discount_vs_profit.png'
)

plt.show()

print("\nRetailPulse Data Analysis Project Completed Successfully!")