
# Create project data - Online Retail Store Analytics Project
# This will be a complete HR-like analytics project but for Retail

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set seed for reproducibility
np.random.seed(42)

# Create sample retail data
start_date = datetime(2023, 1, 1)
dates = [start_date + timedelta(days=x) for x in range(730)]  # 2 years of data

n_records = 1000

data = {
    'TransactionID': range(1001, 1001 + n_records),
    'Date': np.random.choice(dates, n_records),
    'CustomerID': np.random.randint(1001, 1101, n_records),  # 100 customers
    'ProductID': np.random.randint(1, 51, n_records),  # 50 products
    'Category': np.random.choice(['Electronics', 'Clothing', 'Home', 'Sports', 'Books'], n_records),
    'Quantity': np.random.randint(1, 10, n_records),
    'UnitPrice': np.random.uniform(10, 500, n_records).round(2),
    'Region': np.random.choice(['North', 'South', 'East', 'West'], n_records),
    'SalesPersonID': np.random.randint(101, 121, n_records),  # 20 salespeople
    'Status': np.random.choice(['Completed', 'Pending', 'Cancelled'], n_records, p=[0.85, 0.10, 0.05])
}

df = pd.DataFrame(data)
df['TotalSales'] = (df['Quantity'] * df['UnitPrice']).round(2)
df['Date'] = pd.to_datetime(df['Date'])
df = df.sort_values('Date').reset_index(drop=True)

print("Sample Retail Sales Data (First 10 rows):")
print(df.head(10))
print(f"\nTotal Records: {len(df)}")
print(f"\nData Summary:\n{df.describe()}")

# Save to CSV for database import
df.to_csv('retail_sales_data.csv', index=False)
print("\n✓ retail_sales_data.csv created")
