-- Write your query below
SELECT MIN(x - prev_x) AS shortest
FROM (
    SELECT x, LAG(x) OVER (ORDER BY x) AS prev_x   -- previous point in sorted order
    FROM point
) t;                                                -- a subquery in FROM needs an alias