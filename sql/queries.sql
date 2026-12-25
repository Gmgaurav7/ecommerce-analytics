-- Olist E-commerce Analytics (PostgreSQL dialect; DATE_TRUNC/EXTRACT need adaptation for SQLite)
-- Revenue & AOV (delivered orders)
SELECT COUNT(DISTINCT o.order_id) orders, ROUND(SUM(i.price),2) item_revenue,
 ROUND(SUM(i.freight_value),2) freight, ROUND(SUM(i.price)/COUNT(DISTINCT o.order_id),2) aov
FROM orders o JOIN order_items i ON i.order_id=o.order_id WHERE o.order_status='delivered';
-- Monthly trend
SELECT DATE_TRUNC('month',o.order_purchase_timestamp) month, SUM(i.price) revenue, COUNT(DISTINCT o.order_id) orders
FROM orders o JOIN order_items i USING(order_id) WHERE o.order_status='delivered' GROUP BY 1 ORDER BY 1;
-- Category revenue
SELECT COALESCE(t.product_category_name_english,'unknown') product_category_name_english, SUM(i.price) revenue, COUNT(*) items
FROM order_items i JOIN products p USING(product_id) LEFT JOIN category_translation t USING(product_category_name)
JOIN orders o USING(order_id) WHERE o.order_status='delivered' GROUP BY 1 ORDER BY 2 DESC;
-- Delivery & late rate
SELECT AVG(EXTRACT(EPOCH FROM (order_delivered_customer_date-order_purchase_timestamp))/86400) avg_days,
 AVG(CASE WHEN order_delivered_customer_date>order_estimated_delivery_date THEN 1 ELSE 0 END)*100 late_pct
FROM orders WHERE order_status='delivered';
-- Review by late delivery
SELECT o.order_delivered_customer_date>o.order_estimated_delivery_date AS late, AVG(r.review_score)
FROM orders o JOIN reviews r USING(order_id) WHERE o.order_status='delivered' GROUP BY 1;
-- Repeat customers (customer_unique_id is true identity)
SELECT COUNT(*) customers, AVG(orders>1)*100 repeat_pct FROM (
 SELECT c.customer_unique_id, COUNT(DISTINCT o.order_id) orders FROM orders o
 JOIN customers c USING(customer_id) WHERE o.order_status='delivered' GROUP BY 1) x;
-- Payments, sellers, state: analogous GROUP BY payment_type / seller_id / customer_state
