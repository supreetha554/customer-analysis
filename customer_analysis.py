
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

print("=" * 50)
print("CUSTOMER PURCHASE BEHAVIOUR ANALYSIS")
print("=" * 50)

df = pd.read_excel("customer_shopping_behavior-clean.csv.xlsx")

df.columns = df.columns.str.strip()

df.rename(columns={
    "Item Purchased": "Product",
    "Customer ID": "Customer_ID",
    "Purchase Date": "Purchase_Date"
}, inplace=True)

amount_column = next(
    col for col in df.columns
    if col.startswith("Purchase Amount")
)

print("\n--- DATASET ---")
print(df.head())

print("\nDataset Shape:", df.shape)

print("\n--- DATASET INFORMATION ---")
df.info()

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())

df["Total_Sales"] = df[amount_column]

print("\n--- SALES DETAILS ---")
print(df[["Product", "Quantity", "Total_Sales"]])

total_revenue = df["Total_Sales"].sum()
average_sales = df["Total_Sales"].mean()

print("\nTotal Revenue: ", total_revenue)
print("Average Purchase Value: ", average_sales)

sales = df["Total_Sales"].to_numpy()

print("\n--- NUMPY ANALYSIS ---")
print("Total Sales:", np.sum(sales))
print("Average Sales:", np.mean(sales))
print("Maximum Sales:", np.max(sales))
print("Minimum Sales:", np.min(sales))
print("Sales Standard Deviation:", np.std(sales))

product_sales = df.groupby("Product")["Total_Sales"].sum()

print("\n--- SALES BY PRODUCT ---")
print(product_sales)

plt.figure(figsize=(10, 5))

sns.barplot(
    x=product_sales.index,
    y=product_sales.values
)

plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Total Revenue ()")
plt.xticks(rotation=45)
plt.tight_layout()

df["Purchase_Date"] = pd.to_datetime(df["Purchase_Date"])

df["Month"] = df["Purchase_Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Total_Sales"].sum()

print("\n--- MONTHLY SALES ---")
print(monthly_sales)

plt.figure(figsize=(10, 5))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ()")
plt.xticks(rotation=45)
plt.tight_layout()

customer_spending = df.groupby("Customer_ID")["Total_Sales"].sum()

print("\n--- CUSTOMER SPENDING ---")
print(customer_spending)

highest_customer = customer_spending.idxmax()
highest_amount = customer_spending.max()

print("\nHighest Spending Customer:", highest_customer)
print("Total Spending: ", highest_amount)

top_customers = customer_spending.nlargest(10)

plt.figure(figsize=(10, 5))

sns.barplot(
    x=top_customers.index,
    y=top_customers.values
)

plt.title("Top 10 Customers by Spending")
plt.xlabel("Customer ID")
plt.ylabel("Total Spending ()")
plt.xticks(rotation=45)
plt.tight_layout()

plt.figure(figsize=(9, 5))

sns.histplot(
    data=df,
    x="Total_Sales",
    bins=20,
    kde=True
)

plt.title("Customer Purchase Distribution")
plt.xlabel("Purchase Amount ()")
plt.ylabel("Frequency")
plt.tight_layout()

print("\n" + "=" * 50)
print("PROJECT CONCLUSION")
print("=" * 50)

print("1. Total Revenue: ", total_revenue)

print("2. Highest Revenue Product:",
      product_sales.idxmax())

print("3. Highest Revenue Month:",
      monthly_sales.idxmax())

print("4. Highest Spending Customer:",
      highest_customer)

print("5. Highest Customer Spending: ₹",
      highest_amount)

print("\nPROJECT COMPLETED SUCCESSFULLY!")

plt.show()
