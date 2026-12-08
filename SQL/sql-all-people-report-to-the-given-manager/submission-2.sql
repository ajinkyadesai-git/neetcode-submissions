-- Write your query below
WITH RECURSIVE reports AS (
    SELECT employee_id
    FROM employees
    WHERE manager_id = 1 AND employee_id <> 1        -- direct reports of the head: Bob (2)
    UNION ALL
    SELECT e.employee_id
    FROM employees e
    JOIN reports r ON e.manager_id = r.employee_id    -- next level down: Daniel (4), then Luis (7)
)
SELECT employee_id FROM reports;                      -- 2, 4, 7