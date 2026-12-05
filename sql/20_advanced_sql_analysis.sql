-- DAY 6: PROGRAM 20
-- ADVANCED SQL ANALYSIS

-- 1. Categories generating revenue above 1 lakh
SELECT
    Category,
    SUM(Total_Sales) AS Total_Revenue
FROM sales
GROUP BY Category
HAVING SUM(Total_Sales) > 100000
ORDER BY Total_Revenue DESC;


-- 2. Customers who placed more than one order
SELECT
    Customer_ID,
    Customer_Name,
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM sales
GROUP BY Customer_ID, Customer_Name
HAVING COUNT(DISTINCT Order_ID) > 1
ORDER BY Total_Orders DESC;


-- 3. Products generating above-average revenue
SELECT
    Product,
    SUM(Total_Sales) AS Product_Revenue
FROM sales
GROUP BY Product
HAVING SUM(Total_Sales) >
(
    SELECT AVG(Product_Total)
    FROM
    (
        SELECT SUM(Total_Sales) AS Product_Total
        FROM sales
        GROUP BY Product
    ) AS Product_Summary
)
ORDER BY Product_Revenue DESC;