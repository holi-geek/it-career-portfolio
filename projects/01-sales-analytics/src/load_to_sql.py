import sqlite3
import pandas as pd

# Load CSV
df = pd.read_csv('projects/01-sales-analytics/data/sales_data.csv')

# Connect to SQLite database (creates sales.db in data folder)
conn = sqlite3.connect('projects/01-sales-analytics/data/sales.db')

# Write dataframe to SQL table
df.to_sql('sales', conn, if_exists='replace', index=False)

conn.close()
print("Successfully loaded sales_data.csv into SQLite database (sales.db)!")