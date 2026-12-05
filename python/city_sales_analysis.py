import pandas as pd

# Read cleaned dataset
df = pd.read_excel(
    "data/processed/ApexPlanet_cleaned_Sales_Dataset.xlsx"
)

# Group sales by city
city_sales = df.groupby("City").agg(
    Total_Revenue=("Total_Sales", "sum"),
    Total_Quantity=("Quantity", "sum"),
    Total_Orders=("Order_ID", "nunique"),
    Total_Customers=("Customer_ID", "nunique")
).reset_index()

# Sort cities by revenue
city_sales = city_sales.sort_values(
    by="Total_Revenue",
    ascending=False
)

# Display city-wise analysis
print("CITY-WISE SALES ANALYSIS")
print(city_sales.to_string(index=False))

# Find highest revenue city
highest_city = city_sales.iloc[0]

print("\nHIGHEST REVENUE CITY")
print(highest_city)

# Find lowest revenue city
lowest_city = city_sales.iloc[-1]

print("\nLOWEST REVENUE CITY")
print(lowest_city)

# Find city with highest orders
highest_orders_city = city_sales.loc[
    city_sales["Total_Orders"].idxmax()
]

print("\nCITY WITH HIGHEST ORDERS")
print(highest_orders_city)

# Find city with highest quantity sold
highest_quantity_city = city_sales.loc[
    city_sales["Total_Quantity"].idxmax()
]

print("\nCITY WITH HIGHEST QUANTITY SOLD")
print(highest_quantity_city)

# Export city-wise analysis
city_sales.to_excel(
    "outputs/city_sales_analysis.xlsx",
    index=False
)

print("\nCity-wise analysis exported successfully!")