SELECT customer_id, SUM(payment_value) AS total_revenue
FROM orders_with_payments
GROUP BY customer_id
ORDER BY total_revenue DESC;
