-- Write your query below
SELECT player_id,
       event_date,
       SUM(games_played) OVER (
           PARTITION BY player_id          -- restart for each player
           ORDER BY event_date             -- add up in date order
       ) AS games_played_so_far
FROM activity;