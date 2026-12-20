CREATE DATABASE IF NOT EXISTS sales_db;
USE sales_db;

DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    name        VARCHAR(100),
    city        VARCHAR(50)
);

CREATE TABLE orders (
    order_id    INT,
    customer_id INT,
    product     VARCHAR(50),
    quantity    INT,
    price       DECIMAL(10,2),
    order_date  DATE,
    status      VARCHAR(20)
);
