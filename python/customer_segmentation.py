import pandas as pd
import os

# Read cleaned dataset
df = pd.read_excel(
    "data/processed/ApexPlanet_cleaned_Sales_Dataset.xlsx"
)

# Create customer-level summary
customer_data = df.groupby("Customer_ID").agg(
    Customer_Name=("Customer_Name", "first"),
    Total_Revenue=("Total_Sales", "sum"),
    Total_Orders=("Order_ID", "nunique"),
    Total_Quantity=("Quantity", "sum")
).reset_index()

# Calculate Average Order Value
customer_data["Average_Order_Value"] = (
    customer_data["Total_Revenue"] /
    customer_data["Total_Orders"]
)

# Divide customers into four revenue groups
customer_data["Revenue_Quartile"] = pd.qcut(
    customer_data["Total_Revenue"].rank(method="first"),
    q=4,
    labels=["Low", "Medium", "High", "Very High"]
)

# Create three business segments
def assign_segment(value):

    if value == "Very High":
        return "High Value"

    elif value in ["Medium", "High"]:
        return "Regular"

    else:
        return "Low Value"


customer_data["Customer_Segment"] = (
    customer_data["Revenue_Quartile"].apply(assign_segment)
)

# Analyze customer segments
segment_analysis = customer_data.groupby(
    "Customer_Segment"
).agg(
    Total_Customers=("Customer_ID", "nunique"),
    Total_Revenue=("Total_Revenue", "sum"),
    Total_Orders=("Total_Orders", "sum"),
    Average_Revenue=("Total_Revenue", "mean")
).reset_index()

# Sort by revenue
segment_analysis = segment_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)

# Display results
print("\nCUSTOMER SEGMENTATION ANALYSIS")

print(segment_analysis.to_string(index=False))

# Display high-value customers
high_value_customers = customer_data[
    customer_data["Customer_Segment"] == "High Value"
]

print("\nHIGH VALUE CUSTOMERS")

print(
    high_value_customers.sort_values(
        by="Total_Revenue",
        ascending=False
    ).head(10).to_string(index=False)
)

# Export results
os.makedirs("outputs", exist_ok=True)

with pd.ExcelWriter("outputs/customer_segmentation.xlsx") as writer:

    customer_data.to_excel(
        writer,
        sheet_name="Customer Segments",
        index=False
    )

    segment_analysis.to_excel(
        writer,
        sheet_name="Segment Summary",
        index=False
    )

print("\nCustomer Segmentation Exported Successfully!")