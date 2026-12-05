import pandas as pd
df=pd.read_excel("data/raw/ApexPlanet_DataAnalytics_Dataset (1).xlsx")
total_revenue=df["Total_Sales"].sum()
total_orders=df["Order_ID"].nunique()
total_customers=df["Customer_ID"].nunique()
total_quantity=df["Quantity"].sum()
average_order_value=total_revenue/total_orders
print("=============SALES KPI ANALYSIS=============")
print(f"Total Revenue: ${total_revenue:,.2f}")
print(f"Total Orders: {total_orders}")
print(f"Total Customers: {total_customers}")
print(f"Total Quantity: {total_quantity}")
print(f"Average Order Value: ${average_order_value:,.2f}")