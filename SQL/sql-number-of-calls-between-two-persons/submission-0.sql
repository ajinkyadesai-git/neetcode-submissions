-- Write your query below
SELECT LEAST(from_id, to_id)    AS person1,       -- smaller id
       GREATEST(from_id, to_id) AS person2,       -- bigger id
       COUNT(*)                 AS call_count,    -- calls in the pair
       SUM(duration)            AS total_duration -- minutes in the pair
FROM calls
GROUP BY LEAST(from_id, to_id), GREATEST(from_id, to_id);