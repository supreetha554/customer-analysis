import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("CUSTOMER PURCHASE BEHAVIOUR ANALYSIS")

df=pd.read_excel("customer_shopping_behavior-clean.csv.xlsx")
print(df)
print(df.head())
print(df.info())
print(df.isnull().sum())
print("dupliacte record:",df.duplicated().sum())
print(df.describe())
df["Total_Sales"]=df["Quantity"]*df["Price"]
print(df[["Product","Quantity","Price","Total_Sales"]])
print("Total Revenue:",df["Total_Sales"].sum())
print("Average Purchase Value:",df["Total_Sales"].mean())
product_sales=df.groupby("Product")["Total_Sales"].sum()
print("sales by product:")
print(product_sales)

plt.figure(figsize=(8, 5))

product_sales.plot(kind="bar")

plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Total Revenue")
plt.xticks(rotation=0)

#plt.show()
df["Purchase_Date"] = pd.to_datetime(df["Purchase_Date"])

df["Month"] = df["Purchase_Date"].dt.month_name()

monthly_sales = df.groupby("Month")["Total_Sales"].sum()

print("Monthly Sales:")
print(monthly_sales)

plt.figure(figsize=(8, 5))

monthly_sales.plot(kind="bar")

plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Total Revenue")
plt.xticks(rotation=0)

#plt.show()

customer_spending = df.groupby("Customer_ID")["Total_Sales"].sum()

print("Customer Spending:")
print(customer_spending)

highest_customer = customer_spending.idxmax()
highest_amount = customer_spending.max()

print("Highest Spending Customer:", highest_customer)
print("Total Spending:", highest_amount)

plt.figure(figsize=(8, 5))

customer_spending.plot(kind="bar")

plt.title("Customer Spending Analysis")
plt.xlabel("Customer ID")
plt.ylabel("Total Spending")

plt.show()

print("\n--- PROJECT CONCLUSION ---")

print("1. Total revenue generated: ₹", df["Total_Sales"].sum())

print("2. Highest revenue product:",
      product_sales.idxmax())

print("3. Highest revenue month:",
      monthly_sales.idxmax())

print("4. Highest spending customer:",
      customer_spending.idxmax())

print("5. Highest customer spending: ₹",
      customer_spending.max())