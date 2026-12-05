import pandas as pd
df=pd.read_excel("data/raw/ApexPlanet_DataAnalytics_Dataset (1).xlsx")
print(df.head())
print(df.info())
print(df.shape)
print("Missing Values:")
print(df.isnull().sum())
df['Age']=df['Age'].fillna(df['Age'].median())
df['City']=df['City'].fillna("Unknown")
print(df.isnull().sum())
duplicates=df.duplicated().sum()
print("Duplicated Values",duplicates)
print(df.dtypes)
df["Order_Date"]=pd.to_datetime(df["Order_Date"])
expected_sales=df["Quantity"]*df["Unit_Price"]
difference=df["Total_Sales"]-expected_sales
print("Sales mismatches:",(difference.abs()>0.01).sum())
df.to_excel("data/processed/ApexPlabet_cleaned_Sales_Dataset.xlsx",index=False)
print("Cleaned Dataset Exported Successfully")