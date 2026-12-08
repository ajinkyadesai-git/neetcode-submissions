-- Write your query below
WITH ranked AS (
    SELECT p.project_id,
           p.employee_id,
           RANK() OVER (PARTITION BY p.project_id
                        ORDER BY e.experience_years DESC) AS rnk   -- project 1: Khaled 1, John 1, Ali 3
    FROM project p
    JOIN employee e ON e.employee_id = p.employee_id               -- bring in experience
)
SELECT project_id, employee_id
FROM ranked
WHERE rnk = 1;