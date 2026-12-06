-- Write your query below
SELECT player_id,
       MIN(event_date) AS first_login   -- earliest date inside each player's bucket
FROM activity
GROUP BY player_id;                     -- one bucket (one result row) per player