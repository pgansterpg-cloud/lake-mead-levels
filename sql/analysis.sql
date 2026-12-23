SELECT COUNT(*) 
FROM lake_mead_daily_readings;

SELECT * 
FROM lake_mead_daily_readings;

SELECT updated_at, COUNT(*) 
FROM lake_mead_daily_readings
GROUP BY updated_at;

SELECT updated_at AT TIME ZONE 'America/Los_Angeles' AS updated_local,
       count(*)
FROM lake_mead_daily_readings
GROUP BY updated_at
ORDER BY updated_at;

--Annual Summary 
-- get the min, max, and avg every year 
SELECT * FROM annual_summary ORDER BY year;

--these are the two incomplete years 
SELECT *
FROM annual_summary
WHERE days NOT IN (365,366);

--A Summary excluding the first 6 and a half years 
--Dam did not reach full pool until 1941-07-24 
SELECT COUNT(*) 
FROM operational_readings;


