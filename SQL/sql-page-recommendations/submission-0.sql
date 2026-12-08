-- Write your query below
WITH friends AS (
    SELECT user2_id AS fid FROM friendship WHERE user1_id = 1   -- 1 on the left
    UNION
    SELECT user1_id        FROM friendship WHERE user2_id = 1   -- 1 on the right
)
SELECT DISTINCT l.page_id AS recommended_page
FROM likes l
WHERE l.user_id IN (SELECT fid FROM friends)                   -- liked by a friend
  AND l.page_id NOT IN (SELECT page_id FROM likes
                        WHERE user_id = 1);                    -- not already liked by 1