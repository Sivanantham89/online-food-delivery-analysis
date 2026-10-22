CREATE DATABASE food_delivery_db;

USE food_delivery_db;

CREATE TABLE food_orders (
    order_id VARCHAR(30) PRIMARY KEY,
    customer_id VARCHAR(30),
    customer_age INT,
    customer_gender VARCHAR(20),
    city VARCHAR(100),
    area VARCHAR(50),
    restaurant_id VARCHAR(30),
    restaurant_name VARCHAR(150),
    cuisine_type VARCHAR(50),
    order_date DATE,
    order_time VARCHAR(20),
    delivery_time_min DECIMAL(10,2),
    distance_km DECIMAL(10,2),
    order_value DECIMAL(12,2),
    discount_applied DECIMAL(12,2),
    final_amount DECIMAL(12,2),
    payment_mode VARCHAR(30),
    order_status VARCHAR(30),
    cancellation_reason VARCHAR(100),
    delivery_partner_id VARCHAR(30),
    delivery_rating DECIMAL(3,2),
    restaurant_rating DECIMAL(3,2),
    order_day VARCHAR(20),
    peak_hour BOOLEAN,
    profit_margin DECIMAL(6,4)
);

USE food_delivery_db;

SELECT COUNT(*) AS total_orders
FROM food_orders;

SELECT *
FROM food_orders
LIMIT 10;

SELECT order_status, COUNT(*) AS total_orders
FROM food_orders
GROUP BY order_status;

USE food_delivery_db;

SELECT
    COUNT(*) AS total_orders,
    SUM(order_status = 'Delivered') AS delivered_orders,
    SUM(order_status = 'Cancelled') AS cancelled_orders,
    ROUND(
        100.0 * SUM(order_status = 'Cancelled') / COUNT(*), 2
    ) AS cancellation_rate_pct
FROM food_orders;

SELECT
    DATE_FORMAT(order_date, '%Y-%m') AS order_month,
    ROUND(SUM(final_amount), 2) AS revenue
FROM food_orders
WHERE order_status = 'Delivered'
GROUP BY DATE_FORMAT(order_date, '%Y-%m')
ORDER BY order_month;

SELECT
    city,
    COUNT(*) AS total_orders,
    SUM(order_status = 'Delivered') AS delivered_orders,
    SUM(order_status = 'Cancelled') AS cancelled_orders
FROM food_orders
GROUP BY city
ORDER BY total_orders DESC;

SELECT
    cuisine_type,
    COUNT(*) AS delivered_orders,
    ROUND(SUM(final_amount), 2) AS total_revenue
FROM food_orders
WHERE order_status = 'Delivered'
GROUP BY cuisine_type
ORDER BY total_revenue DESC;

SELECT
    customer_id,
    COUNT(*) AS delivered_orders,
    ROUND(SUM(final_amount), 2) AS total_spending
FROM food_orders
WHERE order_status = 'Delivered'
GROUP BY customer_id
ORDER BY total_spending DESC
LIMIT 10;

SELECT
    city,
    COUNT(*) AS delivered_orders,
    ROUND(AVG(delivery_time_min), 2) AS avg_delivery_minutes
FROM food_orders
WHERE order_status = 'Delivered'
GROUP BY city
ORDER BY avg_delivery_minutes DESC;

SELECT
    cancellation_reason,
    COUNT(*) AS cancelled_orders,
    ROUND(
        100.0 * COUNT(*) /
        (SELECT COUNT(*)
         FROM food_orders
         WHERE order_status = 'Cancelled'),
        2
    ) AS pct_of_cancellations
FROM food_orders
WHERE order_status = 'Cancelled'
GROUP BY cancellation_reason
ORDER BY cancelled_orders DESC;

SELECT
    restaurant_id,
    restaurant_name,
    COUNT(*) AS delivered_orders,
    ROUND(AVG(restaurant_rating), 2) AS avg_restaurant_rating,
    ROUND(SUM(final_amount), 2) AS total_revenue
FROM food_orders
WHERE order_status = 'Delivered'
GROUP BY restaurant_id, restaurant_name
ORDER BY total_revenue DESC
LIMIT 10;