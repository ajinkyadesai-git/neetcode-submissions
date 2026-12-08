-- Write your query below
WITH ranked AS (
    SELECT player_id,
           device_id,
           ROW_NUMBER() OVER (PARTITION BY player_id
                              ORDER BY event_date) AS rn   -- 1 = first login
    FROM activity
)
SELECT player_id, device_id
FROM ranked
WHERE rn = 1;                                              -- (1,2), (2,3), (3,1)