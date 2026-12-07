-- Write your query below
SELECT u.name,
       SUM(t.amount) AS balance                 -- Alice: 11000
FROM users u
JOIN transactions t ON t.account = u.account     -- attach name to each amount
GROUP BY u.account, u.name                       -- one bucket per account
HAVING SUM(t.amount) > 10000;                    -- filter AFTER summing