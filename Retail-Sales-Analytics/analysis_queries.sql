-- Retail Sales Analytics: SQL business questions
-- PostgreSQL table name: retail_sales

-- 1. Overall KPIs
SELECT SUM(Sales) AS total_sales, SUM(Profit) AS total_profit,
       SUM(Quantity) AS units_sold, COUNT(DISTINCT Order_ID) AS orders
FROM retail_sales;

-- 2. Sales and profit by region
SELECT Region, SUM(Sales) AS sales, SUM(Profit) AS profit
FROM retail_sales GROUP BY Region ORDER BY sales DESC;

-- 3. Category performance
SELECT Category, SUM(Sales) AS sales, SUM(Profit) AS profit,
       SUM(Quantity) AS units_sold
FROM retail_sales GROUP BY Category ORDER BY sales DESC;

-- 4. Monthly trend
SELECT DATE_TRUNC('month', Order_Date::date) AS month,
       SUM(Sales) AS sales, SUM(Profit) AS profit
FROM retail_sales GROUP BY month ORDER BY month;

-- 5. Top 10 products
SELECT Product, Category, SUM(Sales) AS sales, SUM(Profit) AS profit
FROM retail_sales GROUP BY Product, Category
ORDER BY sales DESC LIMIT 10;

-- 6. Payment method contribution
SELECT Payment_Method, SUM(Sales) AS sales,
       COUNT(DISTINCT Order_ID) AS orders
FROM retail_sales GROUP BY Payment_Method ORDER BY sales DESC;

-- 7. Discount impact
SELECT CASE WHEN Discount = 0 THEN 'No Discount'
            WHEN Discount <= 0.10 THEN '1-10%'
            WHEN Discount <= 0.20 THEN '11-20%'
            ELSE '21-25%' END AS discount_band,
       SUM(Sales) AS sales, SUM(Profit) AS profit,
       AVG(Profit) AS avg_profit
FROM retail_sales GROUP BY discount_band ORDER BY discount_band;

-- 8. City performance
SELECT City, Region, SUM(Sales) AS sales, SUM(Profit) AS profit
FROM retail_sales GROUP BY City, Region ORDER BY sales DESC;

-- 9. Month-over-month sales growth
WITH monthly AS (
  SELECT DATE_TRUNC('month', Order_Date::date) AS month, SUM(Sales) AS sales
  FROM retail_sales GROUP BY month
)
SELECT month, sales,
       LAG(sales) OVER (ORDER BY month) AS previous_month_sales,
       ROUND(100.0 * (sales - LAG(sales) OVER (ORDER BY month))
             / NULLIF(LAG(sales) OVER (ORDER BY month), 0), 2) AS mom_growth_pct
FROM monthly ORDER BY month;

-- 10. Customer sales contribution
SELECT Customer_ID, SUM(Sales) AS sales, COUNT(*) AS orders
FROM retail_sales GROUP BY Customer_ID ORDER BY sales DESC LIMIT 20;
