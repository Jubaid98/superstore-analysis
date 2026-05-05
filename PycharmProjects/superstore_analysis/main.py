import pandas as pd

# Dataset load karo
df = pd.read_csv('train.csv')

# Pehli nazar
print("Shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())
print("\nColumn info:")
print(df.info())
# Missing values check karo
print("\nMissing values:")
print(df.isnull().sum())

# Duplicate rows check karo
print("\nDuplicate rows:", df.duplicated().sum())
# Basic analysis
print("\nTop 5 Categories by Sales:")
print(df.groupby('Category')['Sales'].sum().sort_values(ascending=False))

print("\nTop 5 States by Sales:")
print(df.groupby('State')['Sales'].sum().sort_values(ascending=False).head())
import matplotlib.pyplot as plt

# Category wise sales bar chart
category_sales = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
plt.figure(figsize=(8,5))
plt.bar(category_sales.index, category_sales.values, color='steelblue')
plt.title('Sales by Category')
plt.xlabel('Category')
plt.ylabel('Total Sales')
plt.tight_layout()
plt.show()
# Top 5 States bar chart
state_sales = df.groupby('State')['Sales'].sum().sort_values(ascending=False).head(5)
plt.figure(figsize=(8,5))
plt.bar(state_sales.index, state_sales.values, color='orange')
plt.title('Top 5 States by Sales')
plt.xlabel('State')
plt.ylabel('Total Sales')
plt.tight_layout()
plt.show()
# Pie chart - Region wise sales
region_sales = df.groupby('Region')['Sales'].sum()
plt.figure(figsize=(7,7))
plt.pie(region_sales.values, labels=region_sales.index, autopct='%1.1f%%')
plt.title('Sales by Region')
plt.show()
# Monthly Sales Line Chart
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)
df['Month'] = df['Order Date'].dt.to_period('M')
monthly_sales = df.groupby('Month')['Sales'].sum()
plt.figure(figsize=(12,5))
plt.plot(monthly_sales.index.astype(str), monthly_sales.values, color='green', marker='o')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()