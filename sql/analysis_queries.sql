-- Sales analysis SQL queries
-- Table name assumed: sales_data_clean

-- 1. Overall business KPIs
SELECT
    COUNT(DISTINCT Order_ID) AS total_orders,
    ROUND(SUM(Revenue), 2) AS total_revenue,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND(SUM(Revenue) / COUNT(DISTINCT Order_ID), 2) AS average_order_value
FROM sales_data_clean;

-- 2. Revenue and profit by region
SELECT Region,
       COUNT(DISTINCT Order_ID) AS orders,
       ROUND(SUM(Revenue), 2) AS revenue,
       ROUND(SUM(Profit), 2) AS profit
FROM sales_data_clean
GROUP BY Region
ORDER BY revenue DESC;

-- 3. Category performance
SELECT Category,
       SUM(Quantity) AS units_sold,
       ROUND(SUM(Revenue), 2) AS revenue,
       ROUND(SUM(Profit), 2) AS profit
FROM sales_data_clean
GROUP BY Category
ORDER BY revenue DESC;

-- 4. Monthly revenue trend
SELECT Order_Month,
       ROUND(SUM(Revenue), 2) AS monthly_revenue
FROM sales_data_clean
GROUP BY Order_Month
ORDER BY Order_Month;

-- 5. Sales channel performance
SELECT Sales_Channel,
       COUNT(DISTINCT Order_ID) AS orders,
       ROUND(SUM(Revenue), 2) AS revenue,
       ROUND(SUM(Profit), 2) AS profit
FROM sales_data_clean
GROUP BY Sales_Channel
ORDER BY profit DESC;

-- 6. Top 10 products by revenue
SELECT Product,
       SUM(Quantity) AS units_sold,
       ROUND(SUM(Revenue), 2) AS revenue,
       ROUND(SUM(Profit), 2) AS profit
FROM sales_data_clean
GROUP BY Product
ORDER BY revenue DESC
LIMIT 10;

-- 7. Discount impact: compare average revenue and profit by discount band
SELECT
    CASE
        WHEN Discount = 0 THEN 'No discount'
        WHEN Discount <= 0.05 THEN 'Up to 5%'
        WHEN Discount <= 0.10 THEN '6% to 10%'
        WHEN Discount <= 0.15 THEN '11% to 15%'
        ELSE 'Above 15%'
    END AS discount_band,
    COUNT(*) AS order_lines,
    ROUND(AVG(Revenue), 2) AS average_revenue,
    ROUND(AVG(Profit), 2) AS average_profit
FROM sales_data_clean
GROUP BY discount_band
ORDER BY average_profit DESC;
