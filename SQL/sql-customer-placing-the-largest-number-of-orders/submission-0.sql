-- Write your query below
SELECT customer_number
FROM orders
GROUP BY customer_number       -- one bucket per customer
ORDER BY COUNT(*) DESC         -- most orders first (you can sort by an aggregate)
LIMIT 1;                       -- keep only the top customer