-- Write your query below
WITH grp AS (
    SELECT log_id,
           log_id - ROW_NUMBER() OVER (ORDER BY log_id) AS island   -- 0,0,0,3,3,4
    FROM logs
)
SELECT MIN(log_id) AS start_id,      -- first value of each island
       MAX(log_id) AS end_id         -- last value of each island
FROM grp
GROUP BY island
ORDER BY start_id;                   -- (1,3), (7,8), (10,10)