import pandas as pd

# Read cleaned dataset
df = pd.read_excel(
    "data/processed/ApexPlanet_cleaned_Sales_Dataset.xlsx"
)

# Convert Age into numeric format
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

# Create customer-level dataset
customer_data = df.groupby("Customer_ID").agg(
    Customer_Name=("Customer_Name", "first"),
    Age=("Age", "first"),
    Gender=("Gender", "first"),
    Total_Revenue=("Total_Sales", "sum"),
    Total_Orders=("Order_ID", "nunique"),
    Total_Quantity=("Quantity", "sum")
).reset_index()


# 1. Gender-wise Customer Analysis
gender_analysis = customer_data.groupby("Gender").agg(
    Total_Customers=("Customer_ID", "nunique"),
    Total_Revenue=("Total_Revenue", "sum"),
    Average_Revenue=("Total_Revenue", "mean")
).reset_index()

print("\nGENDER-WISE CUSTOMER ANALYSIS")
print(gender_analysis.to_string(index=False))


# 2. Create Age Groups
customer_data["Age_Group"] = pd.cut(
    customer_data["Age"],
    bins=[0, 18, 25, 35, 45, 55, 65, 100],
    labels=[
        "Below 18",
        "18-25",
        "26-35",
        "36-45",
        "46-55",
        "56-65",
        "Above 65"
    ]
)

# Age-wise analysis
age_analysis = customer_data.dropna(
    subset=["Age_Group"]
).groupby("Age_Group", observed=False).agg(
    Total_Customers=("Customer_ID", "nunique"),
    Total_Revenue=("Total_Revenue", "sum")
).reset_index()

print("\nAGE-WISE CUSTOMER ANALYSIS")
print(age_analysis.to_string(index=False))


# 3. Top 10 Customers
top_customers = customer_data.sort_values(
    by="Total_Revenue",
    ascending=False
).head(10)

print("\nTOP 10 CUSTOMERS")
print(top_customers.to_string(index=False))


# 4. Export Results to Excel
with pd.ExcelWriter(
    "outputs/customer_analysis.xlsx"
) as writer:

    gender_analysis.to_excel(
        writer, sheet_name="Gender Analysis", index=False
    )

    age_analysis.to_excel(
        writer, sheet_name="Age Analysis", index=False
    )

    top_customers.to_excel(
        writer, sheet_name="Top Customers", index=False
    )

print("\nCustomer Analysis Exported Successfully!")