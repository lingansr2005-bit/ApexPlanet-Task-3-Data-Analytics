import pandas as pd
df=pd.read_excel("data/processed/ApexPlanet_cleaned_Sales_Dataset.xlsx")
category_sales=df.groupby("Category").agg(Total_Revenue=("Total_Sales","sum"),
                                          Total_Quantity=("Quantity","sum"),
                                          Total_Orders=("Order_ID","nunique")).reset_index()
category_sales=category_sales.sort_values(by="Total_Revenue",ascending=False)
print("CATEGORY SALES ANALYSIS")
print(category_sales)
highest_category=category_sales.iloc[0]
print("HIGHEST SALES CATEGORY:")
print(highest_category)
lowest_category=category_sales.iloc[-1]
print("LOWEST SALES CATEGORY:")
print(lowest_category)