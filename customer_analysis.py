import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load datasets
sales = pd.read_csv("/Users/prisha/Downloads/sales_data.csv")
customers = pd.read_csv("/Users/prisha/Downloads/customer_churn.csv")

# Display first rows
print("SALES DATA")
print(sales.head())

print("\nCUSTOMER DATA")
print(customers.head())

# Check missing values
print("\nMissing Values in Sales Data")
print(sales.isnull().sum())

print("\nMissing Values in Customer Data")
print(customers.isnull().sum())

# Handle missing values
sales.fillna(0, inplace=True)
customers.fillna("Unknown", inplace=True)

# Convert Date column
sales['Date'] = pd.to_datetime(sales['Date'])

# Extract date parts
sales['Month'] = sales['Date'].dt.month
sales['Year'] = sales['Date'].dt.year
sales['Day'] = sales['Date'].dt.day

print("\nUpdated Sales Data")
print(sales.head())

# Monthly sales analysis
monthly_sales = sales.groupby('Month')['Total_Sales'].sum()

print("\nMonthly Sales")
print(monthly_sales)

monthly_sales.plot(kind='bar')

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.show()

# Merge datasets
data = pd.merge(
    sales,
    customers,
    left_on='Customer_ID',
    right_on='CustomerID',
    how='inner'
)

print("\nMerged Dataset")
print(data.head())

# Top customers
top_customers = data.groupby('Customer_ID')['Total_Sales'].sum()

print("\nTop Customers")
print(top_customers.sort_values(ascending=False).head())

# Regional sales analysis
region_sales = data.groupby('Region')['Total_Sales'].sum()

print("\nRegional Sales")
print(region_sales)

region_sales.plot(kind='pie', autopct='%1.1f%%')

plt.title("Regional Sales Distribution")

plt.ylabel("")

plt.show()

# Product sales analysis
product_sales = data.groupby('Product')['Total_Sales'].sum()

print("\nProduct Sales")
print(product_sales)

product_sales.plot(kind='bar')

plt.title("Product Sales")
plt.xlabel("Product")
plt.ylabel("Sales")

plt.show()

# Pivot table
pivot = pd.pivot_table(
    data,
    values='Total_Sales',
    index='Region',
    columns='Product',
    aggfunc='sum'
)

print("\nPivot Table")
print(pivot)

# Churn rate
churn_rate = customers['Churn'].mean() * 100

print("\nCustomer Churn Rate:")
print(churn_rate)
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load datasets
sales = pd.read_csv("/Users/prisha/Downloads/sales_data.csv")
customers = pd.read_csv("/Users/prisha/Downloads/customer_data.csv")

# Display first rows
print("SALES DATA")
print(sales.head())

print("\nCUSTOMER DATA")
print(customers.head())

# Check missing values
print("\nMissing Values in Sales Data")
print(sales.isnull().sum())

print("\nMissing Values in Customer Data")
print(customers.isnull().sum())

# Handle missing values
sales.fillna(0, inplace=True)
customers.fillna("Unknown", inplace=True)

# Convert Date column
sales['Date'] = pd.to_datetime(sales['Date'])

# Extract date parts
sales['Month'] = sales['Date'].dt.month
sales['Year'] = sales['Date'].dt.year
sales['Day'] = sales['Date'].dt.day

print("\nUpdated Sales Data")
print(sales.head())

# Monthly sales analysis
monthly_sales = sales.groupby('Month')['Total_Sales'].sum()

print("\nMonthly Sales")
print(monthly_sales)

monthly_sales.plot(kind='bar')

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.show()

# Merge datasets
data = pd.merge(
    sales,
    customers,
    left_on='Customer_ID',
    right_on='CustomerID',
    how='inner'
)

print("\nMerged Dataset")
print(data.head())

# Top customers
top_customers = data.groupby('Customer_ID')['Total_Sales'].sum()

print("\nTop Customers")
print(top_customers.sort_values(ascending=False).head())

# Regional sales analysis
region_sales = data.groupby('Region')['Total_Sales'].sum()

print("\nRegional Sales")
print(region_sales)

region_sales.plot(kind='pie', autopct='%1.1f%%')

plt.title("Regional Sales Distribution")

plt.ylabel("")

plt.show()

# Product sales analysis
product_sales = data.groupby('Product')['Total_Sales'].sum()

print("\nProduct Sales")
print(product_sales)

product_sales.plot(kind='bar')

plt.title("Product Sales")
plt.xlabel("Product")
plt.ylabel("Sales")

plt.show()

# Pivot table
pivot = pd.pivot_table(
    data,
    values='Total_Sales',
    index='Region',
    columns='Product',
    aggfunc='sum'
)

print("\nPivot Table")
print(pivot)

# Churn rate
churn_rate = customers['Churn'].mean() * 100

print("\nCustomer Churn Rate:")
print(churn_rate)

