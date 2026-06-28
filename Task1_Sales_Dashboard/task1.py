import pandas as pd

# Load the dataset
df = pd.read_csv(r"C:\Users\chenn\OneDrive\Documents\train.csv\train.csv")

# Look at the first 5 rows
print("--- First 5 Rows ---")
print(df.head())

# Look at the columns and data types
print("\n--- Dataset Summary ---")
print(df.info())

# Check for any missing values across all columns
print("--- Missing Values Count ---")
print(df.isnull().sum())

# Convert 'Order Date' from a text string into a proper Datetime object
df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d/%m/%Y', errors='coerce')

# Verify the date data type conversion worked
print("\n--- Updated Data Types ---")
print(df[['Order Date', 'Sales']].dtypes)
 # 1. Extract Year from the clean Order Date column
df['Year'] = df['Order Date'].dt.year

#Calculate Total Overall Revenue
total_sales = df['Sales'].sum()
print(f"--- 1. Total Overall Sales Revenue ---")
print(f"${total_sales:,.2f}\n")

#Calculate Performance by Product Category
print("--- 2. Sales by Product Category ---")
category_sales = df.groupby('Category')['Sales'].sum().reset_index()
print(category_sales)

#Calculate Performance by Year
print("\n--- 3. Sales Trend by Year ---")
yearly_sales = df.groupby('Year')['Sales'].sum().reset_index()
print(yearly_sales)