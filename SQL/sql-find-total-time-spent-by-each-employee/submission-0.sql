-- Write your query below
SELECT event_day AS day,
       emp_id,
       SUM(out_time - in_time) AS total_time   -- each visit's minutes, added per bucket
FROM employees
GROUP BY event_day, emp_id;                    -- one row per (day, employee) pair