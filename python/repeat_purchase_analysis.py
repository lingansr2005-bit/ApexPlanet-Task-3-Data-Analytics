import pandas as pd

# Load cleaned dataset
df = pd.read_excel(
    "data/processed/ApexPlanet_cleaned_Sales_Dataset.xlsx"
)

# Remove repeated order-line entries for order counting
orders = df.drop_duplicates(
    subset=["Customer_ID", "Order_ID"]
)

# Count orders placed by each customer
customer_orders = orders.groupby("Customer_ID").agg(
    Total_Orders=("Order_ID", "nunique")
).reset_index()

# Identify one-time and repeat customers
total_customers = customer_orders["Customer_ID"].nunique()

one_time_customers = (
    customer_orders["Total_Orders"] == 1
).sum()

repeat_customers = (
    customer_orders["Total_Orders"] > 1
).sum()

# Calculate repeat customer percentage
repeat_percentage = (
    repeat_customers / total_customers
) * 100

# Calculate average orders per customer
average_orders = customer_orders["Total_Orders"].mean()

# Display results
print("\nREPEAT PURCHASE ANALYSIS")
print("------------------------------")

print("Total Customers:", total_customers)
print("One-Time Customers:", one_time_customers)
print("Repeat Customers:", repeat_customers)

print("Repeat Customer Percentage:",
      round(repeat_percentage, 2), "%")

print("Average Orders per Customer:",
      round(average_orders, 2))

# Export customer order details
customer_orders.to_excel(
    "outputs/repeat_purchase_analysis.xlsx",
    index=False
)

print("\nAnalysis exported successfully!")