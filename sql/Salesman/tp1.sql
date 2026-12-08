# 1
SELECT salesman_id, name, city, commission
FROM salesman
WHERE city = 'Paris' OR city ='ROME';

# 2
SELECT ord_no, purch_amt, ord_date, customer_id, salesman_id
FROM orders
WHERE purch_amt BETWEEN 500 AND 4000 AND purch_amt != 948.50 AND purch_amt != 1983.43;

# 3
SELECT c.cust_name, c.city, s.name, s.city, s.commission
FROM customer AS c
JOIN salesman AS s ON c.salesman_id = s.salesman_id
WHERE c.city <> s.city AND s.commission > 0.12;

# 4
SELECT o.ord_no, o.ord_date, o.purch_amt, c.cust_name, c.grade, s.name, s.commission
FROM orders AS o
JOIN customer as c ON o.customer_id = c.customer_id
JOIN salesman as s ON o.salesman_id = s.salesman_id

# 5
SELECT *
FROM salesman
JOIN customer USING (salesman_id)
JOIN orders USING (customer_id, salesman_id)

# 6
SELECT c.cust_name, c.city, o.ord_no, o.ord_date, o.purch_amt
FROM customer AS c
LEFT JOIN orders AS o ON c.customer_id = o.customer_id
ORDER BY o.ord_date ASC;
