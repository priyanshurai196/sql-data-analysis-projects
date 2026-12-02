-- 1. Executive KPI snapshot
SELECT COUNT(DISTINCT order_id) AS total_orders,
       ROUND(SUM(net_sales), 2) AS net_revenue,
       ROUND(SUM(profit), 2) AS total_profit,
       ROUND(100.0 * SUM(profit) / NULLIF(SUM(net_sales), 0), 2) AS profit_margin_pct,
       ROUND(SUM(net_sales) / NULLIF(COUNT(DISTINCT order_id), 0), 2) AS revenue_per_order
FROM orders_cleaned;

-- 2. Monthly revenue and profit trend
SELECT order_month, COUNT(DISTINCT order_id) AS orders,
       ROUND(SUM(net_sales), 2) AS revenue, ROUND(SUM(profit), 2) AS profit
FROM orders_cleaned
GROUP BY order_month ORDER BY order_month;

-- 3. Category performance and contribution
SELECT category, COUNT(DISTINCT order_id) AS orders,
       ROUND(SUM(net_sales), 2) AS revenue, ROUND(SUM(profit), 2) AS profit,
       ROUND(100.0 * SUM(profit) / NULLIF(SUM(net_sales), 0), 2) AS margin_pct
FROM orders_cleaned
GROUP BY category ORDER BY revenue DESC;

-- 4. State / city performance
SELECT state, city, COUNT(DISTINCT order_id) AS orders,
       ROUND(SUM(net_sales), 2) AS revenue, ROUND(SUM(profit), 2) AS profit
FROM orders_cleaned
GROUP BY state, city ORDER BY revenue DESC;

-- 5. Delivery, return and cancellation performance
SELECT delivery_status, COUNT(DISTINCT order_id) AS orders,
       ROUND(100.0 * COUNT(DISTINCT order_id) /
           (SELECT COUNT(DISTINCT order_id) FROM orders_cleaned), 2) AS order_share_pct,
       ROUND(AVG(shipping_days), 2) AS avg_shipping_days
FROM orders_cleaned
GROUP BY delivery_status ORDER BY orders DESC;

-- 6. On-time delivery rate: Delivered orders shipped within five days
SELECT COUNT(DISTINCT CASE WHEN delivery_status = 'Delivered' THEN order_id END) AS delivered_orders,
       COUNT(DISTINCT CASE WHEN on_time_delivery = 1 THEN order_id END) AS on_time_orders,
       ROUND(100.0 * COUNT(DISTINCT CASE WHEN on_time_delivery = 1 THEN order_id END) /
         NULLIF(COUNT(DISTINCT CASE WHEN delivery_status = 'Delivered' THEN order_id END), 0), 2) AS on_time_rate_pct
FROM orders_cleaned;

-- 7. Top 10 products by net revenue
SELECT product, category, SUM(quantity) AS units_sold,
       ROUND(SUM(net_sales), 2) AS revenue, ROUND(SUM(profit), 2) AS profit
FROM orders_cleaned
GROUP BY product, category ORDER BY revenue DESC LIMIT 10;

-- 8. Discount band analysis
SELECT CASE
         WHEN discount_pct = 0 THEN '0%'
         WHEN discount_pct <= .05 THEN '1-5%'
         WHEN discount_pct <= .10 THEN '6-10%'
         WHEN discount_pct <= .15 THEN '11-15%'
         ELSE 'Above 15%'
       END AS discount_band,
       COUNT(DISTINCT order_id) AS orders,
       ROUND(SUM(net_sales), 2) AS net_revenue,
       ROUND(SUM(profit), 2) AS profit
FROM orders_cleaned
GROUP BY discount_band ORDER BY MIN(discount_pct);

-- 9. Customer segment performance
SELECT customer_segment, COUNT(DISTINCT order_id) AS orders,
       COUNT(DISTINCT customer_id) AS customers, ROUND(SUM(net_sales), 2) AS revenue,
       ROUND(SUM(net_sales) / NULLIF(COUNT(DISTINCT customer_id), 0), 2) AS revenue_per_customer
FROM orders_cleaned
GROUP BY customer_segment ORDER BY revenue DESC;
