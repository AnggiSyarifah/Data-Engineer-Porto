SELECT AVG(DATE_PART('day', delivered_date - purchase_date)) AS avg_delivery_days
FROM orders;
