CREATE DATABASE IF NOT EXISTS sales_db;
USE sales_db;

DROP TABLE IF EXISTS orders1;
DROP TABLE IF EXISTS customers3;

CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    name        VARCHAR(150),
    city        VARCHAR(50)
);

CREATE TABLE orders (
    order_id    INT,
    customer_id INT,
    product     VARCHAR(50),
    quantity    INT,
    price       Float(10,2),
    order_date  DATE,
    status      VARCHAR(20)
);
