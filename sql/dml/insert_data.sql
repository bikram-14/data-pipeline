USE sales_db;

INSERT INTO customers (customer_id, name, city) VALUES
(101, 'Asha Rao', 'Hyderabad'),
(102, 'Ravi Kumar', 'Chennai'),
(103, 'Meena Iyer', 'Bengaluru'),
(104, 'Imran Khan', 'Delhi'),
(105, 'Pooja Shah', 'Mumbai'),
(106, 'Arjun Das', 'Kolkata'),
(107, 'Neha Verma', 'Pune');

INSERT INTO orders (order_id, customer_id, product, quantity, price, order_date, status) VALUES
(1, 101, 'Laptop', 1, 55000, '2026-12-01', 'completed'),
(2, 102, 'Mouse', 2, 500, '2026-12-01', 'COMPLETED'),
(3, 103, 'Keyboard', 1, 1500, '2026-12-01', 'cancelled'),
(4, 101, 'Monitor', 2, 9000, '2026-12-02', ' completed'),
(5, 104, 'Laptop', 1, 55000, '2026-12-02', 'COMPLETED'),
(6, 105, 'Mouse', 3, 500, '2026-12-02', 'pending'),
(7, 102, 'Keyboard', 2, 1500, '2026-12-03', 'completed'),
(8, 106, 'Monitor', 1, 9000, '2026-12-03', 'COMPLETED'),
(9, 103, 'Mouse', NULL, 500, '2026-12-03', 'completed'),
(10, 104, 'Laptop', 1, 55000, '2026-12-04', 'completed'),
(10, 104, 'Laptop', 1, 55000, '2026-12-04', 'completed'),
(11, 107, 'Keyboard', 4, 1500, '2026-12-04', 'COMPLETED');
