-- Write your query below
WITH winners AS (
    SELECT wimbledon AS player_id FROM championships
    UNION ALL SELECT fr_open FROM championships
    UNION ALL SELECT us_open FROM championships
    UNION ALL SELECT au_open FROM championships     -- 4 columns → 1 column
)
SELECT p.player_id,
       p.player_name,
       COUNT(*) AS grand_slams_count                -- wins per player
FROM winners w
JOIN players p ON p.player_id = w.player_id         -- inner join drops 0-win players
GROUP BY p.player_id, p.player_name;