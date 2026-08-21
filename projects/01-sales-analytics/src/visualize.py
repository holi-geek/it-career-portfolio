import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set visual style
sns.set_theme(style="whitegrid")

# Connect to database
conn = sqlite3.connect('projects/01-sales-analytics/data/sales.db')

# 1. Monthly Revenue Trend Query
monthly_query = """
SELECT SUBSTR(Order_Date, 1, 7) AS Month, SUM(Sales) AS Total_Sales 
FROM sales 
GROUP BY Month 
ORDER BY Month;
"""
df_monthly = pd.read_sql_query(monthly_query, conn)

# 2. Top Products Query
product_query = """
SELECT Product_Name, SUM(Sales) AS Total_Sales 
FROM sales 
GROUP BY Product_Name 
ORDER BY Total_Sales DESC 
LIMIT 5;
"""
df_products = pd.read_sql_query(product_query, conn)
conn.close()

# Plot 1: Monthly Revenue Trend
plt.figure(figsize=(10, 5))
sns.lineplot(data=df_monthly, x='Month', y='Total_Sales', marker='o', color='#1f77b4', linewidth=2.5)
plt.title('Monthly Revenue Performance (2025)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Month', fontsize=11)
plt.ylabel('Total Sales ($)', fontsize=11)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('projects/01-sales-analytics/screenshots/monthly_trend.png', dpi=300)
plt.close()

# Plot 2: Top 5 Products
plt.figure(figsize=(10, 5))
sns.barplot(data=df_products, x='Total_Sales', y='Product_Name', palette='Blues_r')
plt.title('Top 5 Products by Revenue', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Total Sales ($)', fontsize=11)
plt.ylabel('Product Name', fontsize=11)
plt.tight_layout()
plt.savefig('projects/01-sales-analytics/screenshots/top_products.png', dpi=300)
plt.close()

print("Successfully generated and saved charts to screenshots/ directory!")