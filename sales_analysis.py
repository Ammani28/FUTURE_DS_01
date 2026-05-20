import pandas as pd
import numpy as np
import os

print("--- Sales Analytics Pipeline Started ---")

# 1. Automatic ga Dummy Dataset Create chesthundhi (Real data lenapudu use avthundi)
dates = pd.date_range(start="2025-01-01", end="2026-04-30", freq="h") # hourly data for depth
np.random.seed(42)

mock_data = pd.DataFrame({
    'Order_ID': range(10001, 10001 + len(dates)),
    'Order_Date': dates,
    'Product_Category': np.random.choice(['Electronics', 'Clothing', 'Home Appliances', 'Books'], len(dates), p=[0.4, 0.3, 0.2, 0.1]),
    'Product_Name': np.random.choice(['Laptop', 'Smartphone', 'T-Shirt', 'Jeans', 'Vacuum', 'Blender', 'Novel', 'Textbook'], len(dates)),
    'Quantity': np.random.randint(1, 6, len(dates)),
    'Unit_Price': np.random.choice([800, 500, 25, 45, 150, 60, 15, 35], len(dates)),
    'Region': np.random.choice(['North', 'South', 'East', 'West'], len(dates), p=[0.3, 0.35, 0.2, 0.15])
})

# Fake Null values and Duplicates add chesthunnam pipeline test cheydaniki
mock_data.iloc[10:15, mock_data.columns.get_loc('Quantity')] = np.nan
mock_data = pd.concat([mock_data, mock_data.iloc[100:105]], ignore_index=True)

# 2. Data Cleaning Phase
print(f"Total raw rows loaded: {len(mock_data)}")
print("Checking for missing values...")
print(mock_data.isnull().sum())

# Dropping missing or bad records
mock_data.dropna(subset=['Quantity', 'Unit_Price'], inplace=True)
# Removing duplicate orders
mock_data.drop_duplicates(subset=['Order_ID'], keep='first', inplace=True)

# 3. Feature Engineering (Calculating Total Revenue)
mock_data['Total_Revenue'] = mock_data['Quantity'] * mock_data['Unit_Price']

# 4. Final Output Export
output_file = "cleaned_business_sales_data.csv"
mock_data.to_csv(output_file, index=False)

print("\n--- Process Completed Successfully! ---")
print(f"Cleaned dataset saved as: {os.path.abspath(output_file)}")
print(f"Total clean rows ready for Dashboard: {len(mock_data)}")