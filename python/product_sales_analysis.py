import pandas as pd
df=pd.read_excel( "data/processed/ApexPlanet_cleaned_Sales_Dataset.xlsx")
product_sales=df.groupby("Product").agg(Total_Revenue=("Total_Sales","sum"),
                                            Total_Quantity=("Quantity","sum"),
                                            Total_Orders=("Order_ID","nunique")).reset_index()
product_sales=product_sales.sort_values(by="Total_Revenue",ascending=False)
print("PRODUCT SALES ANALYSIS")
print(product_sales)
highest_product=product_sales.iloc[0]
print("HIGHEST SALES PRODUCT:")
print(highest_product)
lowest_product=product_sales.iloc[-1]
print("LOWEST SALES PRODUCT:")
print(lowest_product)
highest_quantity_product=product_sales.loc[product_sales["Total_Quantity"].idxmax()]
print("HIGHEST QUANTITY SOLD PRODUCT:")
print(highest_quantity_product)