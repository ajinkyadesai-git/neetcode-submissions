-- Write your query below
WITH ranked AS (
    SELECT c.name AS customer_name,
           o.customer_id,
           o.order_id,
           o.order_date,
           ROW_NUMBER() OVER (PARTITION BY o.customer_id
                              ORDER BY o.order_date DESC) AS rn   -- Alice: 07-31 → 1, 07-10 → 2 ...
    FROM orders o
    JOIN customers c ON c.customer_id = o.customer_id
)
SELECT customer_name, customer_id, order_id, order_date
FROM ranked
WHERE rn <= 3                                                     -- top 3 per customer
ORDER BY customer_name, customer_id, order_date DESC;