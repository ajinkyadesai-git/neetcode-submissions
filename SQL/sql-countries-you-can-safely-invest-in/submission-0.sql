-- Write your query below
WITH call_people AS (
    SELECT caller_id AS id, duration FROM calls     -- caller's side
    UNION ALL
    SELECT callee_id AS id, duration FROM calls     -- callee's side
)
SELECT co.name AS country
FROM call_people cp
JOIN person  p  ON p.id = cp.id
JOIN country co ON co.country_code = LEFT(p.phone_number, 3)   -- '051' → Peru
GROUP BY co.name
HAVING AVG(cp.duration) > (SELECT AVG(duration) FROM calls);   -- beat global avg