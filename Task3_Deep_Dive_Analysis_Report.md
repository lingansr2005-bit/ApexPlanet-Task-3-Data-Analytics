# ApexPlanet Data Analytics Internship – Task 3

## Project Title
Deep-Dive Analysis & Interactive Dashboarding

## 1. Introduction

This project focuses on performing deep-dive analysis of sales transaction data to identify business trends, customer purchasing behaviour, product performance and geographical sales patterns.

The project uses Python, SQL and Microsoft Power BI to explore, analyse and visualize sales data. An interactive Power BI dashboard is developed to present key performance indicators (KPIs) and meaningful business insights.

## 2. Project Objectives

- Analyse sales transaction data to understand business performance.
- Identify important sales trends and patterns.
- Evaluate customer purchasing behaviour and repeat purchases.
- Identify high-performing products and categories.
- Compare sales performance across different cities.
- Develop an interactive Power BI dashboard.
- Provide data-driven recommendations to support business decisions.

## 3. Tools and Technologies

- Python – Data analysis and visualization.
- Pandas and NumPy – Data manipulation.
- MySQL – SQL-based business analysis.
- Microsoft Power BI – Interactive dashboard development.
- Microsoft Excel – Dataset management.
- GitHub – Project version control and documentation.
## 4. Dataset Description

The project uses a cleaned sales transaction dataset containing information about customer orders, products, categories, geographical locations and sales revenue.

### Dataset Overview

| Description | Details |
|---|---|
| Total Records | 1,000 |
| Total Columns | 12 |
| Unique Orders | 992 |
| Unique Customers | 947 |
| Duplicate Rows | 0 |
| Missing Values | 0 |
| Total Products | 6 |
| Total Categories | 5 |
| Date Range | January 2025 – January 2026 |

### Dataset Columns

- Order_ID – Unique order identification.
- Order_Date – Date of the transaction.
- Customer_ID – Customer identification.
- Customer_Name – Customer name.
- Age – Customer age.
- Gender – Customer gender.
- City – Customer location.
- Product – Purchased product.
- Category – Product category.
- Quantity – Number of units purchased.
- Unit_Price – Price per unit.
- Total_Sales – Total transaction sales amount.

## 5. Key Performance Indicators (KPIs)

Five important KPIs were selected to evaluate overall business performance.

### KPI 1: Total Revenue

**Formula:**

Total Revenue = SUM(Total_Sales)

**Result:** ₹139,399,439.65

**Business Purpose:** Measures the total revenue generated from sales transactions.

### KPI 2: Total Orders

**Formula:**

Total Orders = DISTINCTCOUNT(Order_ID)

**Result:** 992

**Business Purpose:** Measures the number of unique customer orders received by the business.

### KPI 3: Total Customers

**Formula:**

Total Customers = DISTINCTCOUNT(Customer_ID)

**Result:** 947

**Business Purpose:** Identifies the number of unique customers who purchased products.

### KPI 4: Total Quantity Sold

**Formula:**

Total Quantity = SUM(Quantity)

**Result:** 5,435

**Business Purpose:** Measures the total number of product units sold.

### KPI 5: Average Order Value (AOV)

**Formula:**

AOV = Total Revenue / Total Orders

**Result:** ₹140,523.63

**Business Purpose:** Measures the average revenue generated per order and helps evaluate customer spending behaviour.

## 6. KPI Summary

| KPI | Value |
|---|---:|
| Total Revenue | ₹139.40 Million |
| Total Orders | 992 |
| Total Customers | 947 |
| Total Quantity | 5,435 |
| Average Order Value | ₹140,523.63 |

These KPIs provide an overview of sales performance and support further business analysis.
## 7. Customer Segmentation Analysis

Customer segmentation is performed to understand customer purchasing behaviour and identify opportunities to improve customer retention.

Customers are divided into two groups based on their purchasing frequency.

### 7.1 One-Time Customers

One-time customers are customers who placed only one unique order during the analysis period.

- Number of one-time customers: 895
- Business observation: Most customers made only one purchase.
- Business opportunity: Encourage these customers to make additional purchases through personalised offers and promotional campaigns.

### 7.2 Repeat Customers

Repeat customers are customers who placed more than one unique order during the analysis period.

- Number of repeat customers: 52
- Repeat customer rate: 5.49%
- Business observation: A relatively small proportion of customers made multiple purchases.
- Business opportunity: Introduce loyalty programmes, discounts and personalised product recommendations to encourage repeat purchases.

### 7.3 Customer Segmentation Summary

| Customer Segment | Number of Customers |
|---|---:|
| One-Time Customers | 895 |
| Repeat Customers | 52 |
| Total Customers | 947 |

### 7.4 Repeat Customer Rate

Formula:

Repeat Customer Rate = (Repeat Customers / Total Customers) × 100

Calculation:

(52 / 947) × 100 = 5.49%

### 7.5 Business Insights

1. Most customers made only one purchase.
2. Repeat purchasing represents an opportunity for business growth.
3. Customer loyalty programmes may encourage additional purchases.
4. Personalised promotions can help improve customer engagement.
5. Customer purchase frequency should be monitored regularly.
## 8. Product Performance Analysis

Product performance analysis helps identify the products and categories that contribute significantly to overall business revenue.

The analysis focuses on product-wise sales, category-wise revenue and product performance.

### 8.1 Product Analysis

The dataset contains six products:

- Mobile
- Laptop
- Book
- Chair
- Shoes
- Rice

The products are analysed based on their total sales revenue and quantity sold.

### 8.2 Top-Performing Product

The Laptop is the highest-revenue product in the dataset.

- Product: Laptop
- Revenue: Approximately ₹25.44 million

This indicates that laptops make a significant contribution to the business's overall sales revenue.

### 8.3 Category-Wise Sales Analysis

The dataset contains five product categories:

- Electronics
- Education
- Furniture
- Fashion
- Grocery

Electronics is the highest-revenue category, generating approximately ₹50.78 million.

### 8.4 Business Insights

1. Electronics is the leading revenue-generating category.
2. Laptops are the highest-revenue product.
3. Product-wise analysis helps identify high-performing products.
4. Category-wise analysis helps management understand revenue distribution.
5. Low-performing products can be evaluated for pricing, promotion and marketing improvements.

### 8.5 Business Recommendations

- Maintain sufficient inventory of high-performing products.
- Develop promotional campaigns for products with lower sales.
- Monitor product demand regularly.
- Analyse category-wise revenue to support inventory planning.
- Use product performance trends to improve business decisions.
## 9. Geographical Sales Analysis

### 9.1 Objective

The objective of geographical sales analysis is to understand how sales revenue is distributed across different cities and identify the cities that generate the highest revenue.

### 9.2 Analysis Performed

The City column was used to analyse geographical sales performance.

The following analysis was performed:

- Calculated total revenue for each city.
- Compared sales performance across cities.
- Identified the highest-revenue city.
- Used a city-wise sales chart in Power BI to understand geographical sales distribution.

### 9.3 Key Findings

- Patna generated approximately ₹19.29 million in revenue.
- Sales revenue varies across different cities.
- The city-wise comparison helps identify locations with strong sales performance.

### 9.4 Business Recommendations

1. Focus marketing campaigns on cities generating higher revenue.
2. Identify reasons for lower sales in other cities.
3. Plan product inventory based on city-wise demand.
4. Introduce location-based offers to attract new customers.
5. Monitor city-wise sales performance regularly.

### 9.5 Conclusion

Geographical sales analysis helps the business understand regional sales performance and identify opportunities for growth. The findings can support better marketing, inventory planning, and business decisions.
## 10. Sales Trend Analysis

### 10.1 Objective

The objective of sales trend analysis is to understand how revenue changes over time and identify monthly sales patterns.

### 10.2 Analysis Performed

The Order_Date and Total_Sales columns were used for monthly sales analysis.

The following activities were performed:

- Grouped sales data by month.
- Calculated total revenue for each month.
- Compared monthly sales performance.
- Created a monthly sales trend line chart in Power BI.

### 10.3 Key Findings

- The dataset contains sales records from January 2025 to January 2026.
- Monthly revenue helps identify changes in business performance.
- The line chart makes it easier to observe increases and decreases in sales over time.
- January 2026 contains only five orders, so it represents a partial month and should not be directly compared with complete months.

### 10.4 Business Recommendations

1. Monitor monthly revenue to identify sales patterns.
2. Investigate months with lower revenue.
3. Plan marketing campaigns during periods of lower sales.
4. Maintain sufficient inventory during high-sales periods.
5. Use monthly trends to support future sales planning.

### 10.5 Conclusion

Sales trend analysis helps businesses understand revenue changes over time. The monthly sales trend dashboard provides useful information for monitoring performance and making better business decisions.
## 11. Overall Business Insights and Recommendations

### 11.1 Overall Business Insights

Based on the sales, customer, product, and geographical analysis, the following insights were identified:

1. **Revenue Performance:** The business generated approximately ₹139.40 million in total revenue.
2. **Order Performance:** A total of 992 unique orders were recorded.
3. **Customer Performance:** The dataset contains 947 unique customers.
4. **Customer Retention:** Only 52 customers made repeat purchases, indicating an opportunity to improve customer retention.
5. **Product Performance:** Laptop was the highest-revenue individual product, generating approximately ₹25.44 million.
6. **Category Performance:** Electronics was the highest-revenue category, generating approximately ₹50.78 million.
7. **Geographical Performance:** Patna generated approximately ₹19.29 million in revenue.
8. **Sales Trends:** Monthly sales analysis helps identify changes in revenue and supports business planning.

### 11.2 Business Recommendations

1. **Improve Customer Retention:** Introduce loyalty programs, repeat-purchase offers, and personalised promotions.
2. **Focus on High-Performing Products:** Maintain sufficient inventory for products generating higher revenue.
3. **Strengthen Marketing:** Develop targeted marketing campaigns for different customer segments.
4. **Improve Regional Sales:** Identify opportunities to increase revenue in lower-performing cities.
5. **Monitor Monthly Performance:** Regularly review monthly revenue and investigate significant changes.
6. **Use Data-Driven Decisions:** Use Power BI dashboards to monitor KPIs and support business decisions.

### 11.3 Expected Business Benefits

- Better understanding of sales performance.
- Improved customer retention strategies.
- More effective product and inventory planning.
- Better geographical marketing decisions.
- Faster identification of business opportunities.
- Improved decision-making through interactive dashboards.

### 11.4 Conclusion

The deep-dive analysis provides useful insights into sales performance, customer purchasing behaviour, product revenue, geographical distribution, and monthly sales trends.

The interactive Power BI dashboard helps users explore the data through KPI cards, charts, and slicers. These findings and recommendations can support better business planning and data-driven decision-making.
## 12. Final Project Conclusion

The ApexPlanet Data Analytics Internship Task 3 focused on deep-dive sales analysis and interactive dashboard development.

The project involved analysing and understanding sales transaction data using Python, SQL, Excel, and Power BI.

The major activities completed include:

- Analysing and validating the cleaned sales dataset.
- Defining important business KPIs.
- Analysing customer purchasing behaviour.
- Identifying high-performing products and categories.
- Examining geographical sales performance.
- Analysing monthly sales trends.
- Developing interactive Power BI dashboards.
- Preparing business insights and recommendations.

The analysis identified important business metrics, including total revenue of approximately ₹139.40 million, 992 unique orders, and 947 unique customers.

The Power BI dashboard provides interactive visualisations that help users explore sales performance and understand business trends.

Overall, this project improved my practical knowledge of data cleaning, data analysis, SQL, KPI development, data visualisation, and business intelligence.

This internship task provided valuable hands-on experience in solving business problems through data analysis and making data-driven recommendations.