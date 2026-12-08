-- Write your query below
SELECT COALESCE(e.employee_id, s.employee_id) AS employee_id
FROM employees e
FULL OUTER JOIN salaries s ON s.employee_id = e.employee_id   -- keep both sides
WHERE e.name IS NULL OR s.salary IS NULL                       -- one side missing
ORDER BY employee_id;