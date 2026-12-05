import pandas as pd
import matplotlib.pyplot as plt

# Read cleaned dataset
df = pd.read_excel(
    "data/processed/ApexPlanet_cleaned_Sales_Dataset.xlsx"
)

# Convert Order_Date into datetime
df["Order_Date"] = pd.to_datetime(df["Order_Date"])


# ==================================
# 1. MONTHLY SALES LINE CHART
# ==================================

monthly_sales = df.groupby(
    df["Order_Date"].dt.to_period("M")
)["Total_Sales"].sum()

plt.figure(figsize=(10, 5))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o"
)

plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("outputs/monthly_sales.png")
plt.show()


# ==================================
# 2. CATEGORY SALES BAR CHART
# ==================================

category_sales = df.groupby(
    "Category"
)["Total_Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))

plt.bar(
    category_sales.index,
    category_sales.values
)

plt.title("Category-wise Sales Analysis")
plt.xlabel("Category")
plt.ylabel("Total Revenue")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("outputs/category_sales.png")
plt.show()


# ==================================
# 3. PRODUCT SALES BAR CHART
# ==================================

product_sales = df.groupby(
    "Product"
)["Total_Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))

plt.bar(
    product_sales.index,
    product_sales.values
)

plt.title("Product-wise Sales Analysis")
plt.xlabel("Product")
plt.ylabel("Total Revenue")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("outputs/product_sales.png")
plt.show()


# ==================================
# 4. CITY SALES BAR CHART
# ==================================

city_sales = df.groupby(
    "City"
)["Total_Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 5))

plt.bar(
    city_sales.index,
    city_sales.values
)

plt.title("City-wise Sales Analysis")
plt.xlabel("City")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("outputs/city_sales.png")
plt.show()


print("All Data Visualizations Created Successfully!")