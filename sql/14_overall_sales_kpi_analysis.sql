-- 1. Total Revenue
SELECT SUM(Total_Sales) AS Total_Revenue
FROM sales;

-- 2. Total Orders
SELECT COUNT(DISTINCT Order_ID) AS Total_Orders
FROM sales;

-- 3. Total Customers
SELECT COUNT(DISTINCT Customer_ID) AS Total_Customers
FROM sales;

-- 4. Total Quantity Sold
SELECT SUM(Quantity) AS Total_Quantity
FROM sales;

-- 5. Average Order Value
SELECT
    SUM(Total_Sales) / COUNT(DISTINCT Order_ID)
    AS Average_Order_Value
FROM sales;