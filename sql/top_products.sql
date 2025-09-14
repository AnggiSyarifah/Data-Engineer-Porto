SELECT product_id, COUNT(order_id) AS total_orders
FROM order_items
GROUP BY product_id
ORDER BY total_orders DESC
LIMIT 10;
