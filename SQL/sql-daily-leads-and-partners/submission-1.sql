-- Write your query below
SELECT date_id,
       make_name,
       COUNT(DISTINCT lead_id)    AS unique_leads,     -- {0,1} → 2
       COUNT(DISTINCT partner_id) AS unique_partners   -- {0,1,2} → 3
FROM daily_sales
GROUP BY date_id, make_name;                           -- one row per day + make