-- Write your query below
WITH gaps AS (
    SELECT user_id,
           LEAD(visit_date, 1, DATE '2021-01-01')                  -- next visit, or "today"
               OVER (PARTITION BY user_id ORDER BY visit_date)
           - visit_date AS window_days                             -- days between (Postgres)
    FROM user_visits
)
SELECT user_id, MAX(window_days) AS biggest_window
FROM gaps
GROUP BY user_id
ORDER BY user_id;                                                  -- (1,39), (2,65), (3,51)