-- Write your query below
WITH ranked AS (
    SELECT p.product_name,
           o.product_id,
           o.order_id,
           o.order_date,
           RANK() OVER (PARTITION BY o.product_id
                        ORDER BY o.order_date DESC) AS rnk   -- mouse: 3 → 1, 7 → 1, 2 → 3
    FROM orders o
    JOIN products p ON p.product_id = o.product_id
)
SELECT product_name, product_id, order_id, order_date
FROM ranked
WHERE rnk = 1                                                -- newest date, ties kept
ORDER BY product_name, product_id, order_id;