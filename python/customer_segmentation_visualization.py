import pandas as pd
import matplotlib.pyplot as plt
import os

# Read customer segmentation dataset
df = pd.read_excel(
    "outputs/customer_segmentation.xlsx",
    sheet_name="Customer Segments"
)

# Group customers by segment
segment_data = df.groupby("Customer_Segment").agg(
    Total_Customers=("Customer_ID", "nunique"),
    Total_Revenue=("Total_Revenue", "sum")
).reset_index()

# Create output directory
os.makedirs("outputs/charts", exist_ok=True)


# ==================================
# CHART 1: CUSTOMER DISTRIBUTION
# ==================================

plt.figure(figsize=(8, 5))

plt.bar(
    segment_data["Customer_Segment"],
    segment_data["Total_Customers"]
)

plt.title("Customer Distribution by Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig(
    "outputs/charts/customer_distribution.png"
)

plt.show()


# ==================================
# CHART 2: REVENUE BY SEGMENT
# ==================================

plt.figure(figsize=(8, 5))

plt.bar(
    segment_data["Customer_Segment"],
    segment_data["Total_Revenue"]
)

plt.title("Revenue Contribution by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Total Revenue")

plt.tight_layout()

plt.savefig(
    "outputs/charts/revenue_by_segment.png"
)

plt.show()


# ==================================
# CHART 3: REVENUE PERCENTAGE
# ==================================

total_revenue = segment_data["Total_Revenue"].sum()

segment_data["Revenue_Percentage"] = (
    segment_data["Total_Revenue"] / total_revenue
) * 100

print("\nCUSTOMER SEGMENT REVENUE CONTRIBUTION")

print(
    segment_data[
        ["Customer_Segment", "Revenue_Percentage"]
    ].to_string(index=False)
)

print("\nVISUALIZATION COMPLETED SUCCESSFULLY!")