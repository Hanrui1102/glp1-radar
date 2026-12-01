-- How large was each trial, and in how many countries or territories were sites listed?
SELECT t.label, t.enrollment AS enrolled, t.enrollment_type, COUNT(c.country) AS countries
FROM trial AS t LEFT JOIN trial_country AS c USING (nct_id)
GROUP BY t.nct_id, t.label, t.enrollment, t.enrollment_type
ORDER BY enrolled DESC;

-- Which countries or territories were listed in all four trials?
SELECT country, COUNT(*) AS trials
FROM trial_country
GROUP BY country
HAVING COUNT(*) = (SELECT COUNT(*) FROM trial)
ORDER BY country;

-- What did each primary outcome measure, and when?
SELECT t.label, o.measure, o.time_frame
FROM trial AS t JOIN primary_outcome AS o USING (nct_id)
ORDER BY t.label, o.position;
