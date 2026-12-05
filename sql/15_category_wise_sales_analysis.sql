-- DAY 6: PROGRAM 15
-- CATEGORY-WISE SALES ANALYSIS

-- 1. Revenue by Category
SELECT
    Category,
    SUM(Total_Sales) AS Total_Revenue
FROM sales
GROUP BY Category
ORDER BY Total_Revenue DESC;


-- 2. Quantity Sold by Category
SELECT
    Category,
    SUM(Quantity) AS Total_Quantity
FROM sales
GROUP BY Category
ORDER BY Total_Quantity DESC;


-- 3. Orders by Category
SELECT
    Category,
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM sales
GROUP BY Category
ORDER BY Total_Orders DESC;


-- 4. Customers by Category
SELECT
    Category,
    COUNT(DISTINCT Customer_ID) AS Total_Customers
FROM sales
GROUP BY Category
ORDER BY Total_Customers DESC;