import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set random seed for reproducibility
np.random.seed(42)

# Generate date range for 2025
start_date = datetime(2025, 1, 1)
end_date = datetime(2025, 12, 31)
date_range = [start_date + timedelta(days=int(np.random.randint(0, 365))) for _ in range(5000)]

regions = ['Nairobi', 'Mombasa', 'Kisumu', 'Nakuru', 'Eldoret']
categories = ['Electronics', 'Furniture', 'Office Supplies', 'Clothing']
products = {
    'Electronics': ['Laptop', 'Smartphone', 'Monitor', 'Headphones'],
    'Furniture': ['Office Chair', 'Desk', 'Bookshelf', 'Cabinet'],
    'Office Supplies': ['Printer Paper', 'Pens', 'Notebooks', 'Stapler'],
    'Clothing': ['Jacket', 'Shirt', 'Trousers', 'Shoes']
}
unit_prices = {
    'Laptop': 800, 'Smartphone': 500, 'Monitor': 200, 'Headphones': 50,
    'Office Chair': 150, 'Desk': 250, 'Bookshelf': 120, 'Cabinet': 300,
    'Printer Paper': 10, 'Pens': 2, 'Notebooks': 5, 'Stapler': 8,
    'Jacket': 60, 'Shirt': 25, 'Trousers': 40, 'Shoes': 70
}

data = []
for i in range(1, 5001):
    order_id = f"ORD-{10000 + i}"
    order_date = sorted(date_range)[i-1]
    region = np.random.choice(regions, p=[0.4, 0.2, 0.15, 0.15, 0.1])
    category = np.random.choice(categories)
    product = np.random.choice(products[category])
    quantity = int(np.random.randint(1, 6))
    price = unit_prices[product]
    sales = quantity * price
    customer_id = f"CUST-{np.random.randint(100, 500)}"

    data.append([order_id, order_date.strftime('%Y-%m-%d'), customer_id, region, category, product, quantity, price, sales])

df = pd.DataFrame(data, columns=['Order_ID', 'Order_Date', 'Customer_ID', 'Region', 'Product_Category', 'Product_Name', 'Quantity', 'Unit_Price', 'Sales'])

# Save to data folder
df.to_csv('projects/01-sales-analytics/data/sales_data.csv', index=False)
print("Successfully generated sales_data.csv with 5,000 rows!")