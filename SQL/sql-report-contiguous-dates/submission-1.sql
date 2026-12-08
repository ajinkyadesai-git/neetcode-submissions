WITH days AS (
    SELECT CAST(fail_date AS DATE) AS d, 'failed' AS state
    FROM failed
    WHERE CAST(fail_date AS DATE) BETWEEN '2019-01-01' AND '2019-12-31'
    UNION ALL
    SELECT CAST(success_date AS DATE), 'succeeded'
    FROM succeeded
    WHERE CAST(success_date AS DATE) BETWEEN '2019-01-01' AND '2019-12-31'
),
grp AS (
    SELECT state, d,
           d - CAST(ROW_NUMBER() OVER (PARTITION BY state ORDER BY d) AS INT) AS island
    FROM days
)
SELECT state AS period_state,
       TO_CHAR(MIN(d), 'YYYY-MM-DD') AS start_date,     -- 2019-01-01, not a timestamp
       TO_CHAR(MAX(d), 'YYYY-MM-DD') AS end_date
FROM grp
GROUP BY state, island
ORDER BY MIN(d);                                       -- sort by the real date