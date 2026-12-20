USE sales_db;

DROP TABLE IF EXISTS silver_orders;

CREATE TABLE silver_orders AS
SELECT DISTINCT
    order_id,
    customer_id,
    product,
    quantity,
    price,
    order_date,
    UPPER(TRIM(status)) AS status,
    quantity * price    AS total_amount
FROM orders
WHERE quantity IS NOT NULL;
