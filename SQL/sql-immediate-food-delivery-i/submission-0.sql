-- Write your query below
SELECT ROUND(
         100.0 * SUM(CASE WHEN order_date = customer_pref_delivery_date
                          THEN 1 ELSE 0 END)   -- 2 immediate orders
         / COUNT(*),                            -- 6 orders in total
       2) AS immediate_percentage             -- 33.33
FROM delivery;