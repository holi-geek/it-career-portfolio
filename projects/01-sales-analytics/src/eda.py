import pandas as pd

# Load dataset
df = pd.read_csv('projects/01-sales-analytics/data/sales_data.csv')

print("=== DATASET INFO ===")
print(df.info())
print("\n=== FIRST 5 ROWS ===")
print(df.head())

# Business Questions Analysis
print("\n=== 1. TOTAL REVENUE ===")
total_revenue = df['Sales'].sum()
print(f"Total Revenue: ${total_revenue:,.2f}")

print("\n=== 2. TOP 5 PRODUCTS BY REVENUE ===")
top_products = df.groupby('Product_Name')['Sales'].sum().reset_index()
top_products = top_products.sort_values(by='Sales', ascending=False).head(5)
print(top_products.to_string(index=False))

print("\n=== 3. SALES BY REGION ===")
regional_sales = df.groupby('Region')['Sales'].sum().reset_index()
regional_sales = regional_sales.sort_values(by='Sales', ascending=False)
print(regional_sales.to_string(index=False))

print("\n=== 4. MONTHLY TRENDS ===")
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['Month'] = df['Order_Date'].dt.to_period('M')
monthly_sales = df.groupby('Month')['Sales'].sum().reset_index()
print(monthly_sales.to_string(index=False))