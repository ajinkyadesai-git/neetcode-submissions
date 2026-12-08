-- Write your query below
SELECT s.id, s.name
FROM students s
LEFT JOIN departments d
  ON d.id = s.department_id       -- try to find the student's department
WHERE d.id IS NULL;               -- no match → invalid (John 14, Daiana 33)