-- Write your query below
SELECT actor_id, director_id
FROM actor_director
GROUP BY actor_id, director_id     -- one bucket per pair
HAVING COUNT(*) >= 3;              -- "at least 3" → >=