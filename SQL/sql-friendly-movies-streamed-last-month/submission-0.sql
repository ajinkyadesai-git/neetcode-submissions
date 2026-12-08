-- Write your query below
SELECT DISTINCT c.title
FROM tv_program t
JOIN content c ON c.content_id = t.content_id      -- attach title + flags
WHERE c.kids_content = 'Y'                         -- kid-friendly
  AND c.content_type = 'Movies'                    -- movies only
  AND t.program_date >= '2020-06-01'
  AND t.program_date <  '2020-07-01';              -- June 2020 (works with timestamps)