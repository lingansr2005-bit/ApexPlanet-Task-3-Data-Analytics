-- DAY 6: PROGRAM 18
-- MONTHLY SALES TREND ANALYSIS

-- 1. Monthly Revenue
SELECT
    YEAR(Order_Date) AS Sales_Year,
    MONTH(Order_Date) AS Sales_Month,
    MONTHNAME(Order_Date) AS Month_Name,
    SUM(Total_Sales) AS Monthly_Revenue
FROM sales
GROUP BY
    YEAR(Order_Date),
    MONTH(Order_Date),
    MONTHNAME(Order_Date)
ORDER BY
    Sales_Year,
    Sales_Month;


-- 2. Monthly Order Count
SELECT
    YEAR(Order_Date) AS Sales_Year,
    MONTHNAME(Order_Date) AS Month_Name,
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM sales
GROUP BY
    YEAR(Order_Date),
    MONTH(Order_Date)
ORDER BY
    Sales_Year,
    MIN(Order_Date);


-- 3. Monthly Quantity Sold
SELECT
    YEAR(Order_Date) AS Sales_Year,
    MONTHNAME(Order_Date) AS Month_Name,
    SUM(Quantity) AS Total_Quantity
FROM sales
GROUP BY
    YEAR(Order_Date),
    MONTH(Order_Date)
ORDER BY
    Sales_Year,
    MIN(Order_Date);