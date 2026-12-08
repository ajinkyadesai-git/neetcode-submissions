-- Write your query below
WITH marked AS (
    SELECT student_id,
           score,
           MAX(score) OVER (PARTITION BY exam_id) AS hi,   -- exam 10: 90
           MIN(score) OVER (PARTITION BY exam_id) AS lo    -- exam 10: 70
    FROM exam
),
loud AS (
    SELECT DISTINCT student_id
    FROM marked
    WHERE score = hi OR score = lo                         -- ever top or bottom
)
SELECT s.student_id, s.student_name
FROM student s
WHERE s.student_id IN (SELECT student_id FROM exam)        -- took at least one exam
  AND s.student_id NOT IN (SELECT student_id FROM loud)    -- never loud
ORDER BY s.student_id;                                     -- Stella