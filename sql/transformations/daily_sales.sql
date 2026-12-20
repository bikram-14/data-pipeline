USE sales_db;

DROP TABLE IF EXISTS gold_daily_sales;

CREATE TABLE gold_daily_sales AS
SELECT
    order_date,
    COUNT(*)          AS total_orders,
    SUM(total_amount) AS total_sales
FROM silver_orders
WHERE status = 'COMPLETED'
GROUP BY order_date
ORDER BY order_date;
