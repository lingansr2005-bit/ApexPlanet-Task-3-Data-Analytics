import pandas as pd
df=pd.read_excel("data/processed/ApexPlanet_cleaned_Sales_Dataset.xlsx")
df['Order_Date']=pd.to_datetime(df['Order_Date'])
df["Month"]=df["Order_Date"].dt.month
df["Year"]=df["Order_Date"].dt.year
monthly_sales=df.groupby(["Year","Month"])["Total_Sales"].sum().reset_index()
print("MONTHLY SALES ANALYSIS")
print(monthly_sales)
highest_month=monthly_sales.loc[monthly_sales["Total_Sales"].idxmax()]
print("HIGHEST SALES MONTH:")
print(highest_month)
lowest_month=monthly_sales.loc[monthly_sales["Total_Sales"].idxmin()]
print("LOWEST SALES MONTH:")
print(lowest_month)


