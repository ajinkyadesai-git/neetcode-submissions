-- Write your query below
WITH ranked AS (
    SELECT transaction_id,
           RANK() OVER (PARTITION BY CAST(day AS DATE)        -- group by calendar date
                        ORDER BY amount DESC) AS rnk          -- 04-29: ids 1 and 6 both → 1
    FROM transactions
)
SELECT transaction_id
FROM ranked
WHERE rnk = 1
ORDER BY transaction_id;                                      -- 1, 5, 6, 8