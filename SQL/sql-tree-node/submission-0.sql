-- Write your query below
SELECT id,
       CASE
         WHEN p_id IS NULL THEN 'Root'                        -- no parent
         WHEN id IN (SELECT p_id FROM tree
                     WHERE p_id IS NOT NULL) THEN 'Inner'     -- someone's parent
         ELSE 'Leaf'                                          -- parent, no children
       END AS type
FROM tree
ORDER BY id;