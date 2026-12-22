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
SELECT
	EXTRACT (YEAR FROM (observed_on)) AS year,
	MIN(elevation_ft) AS min_water_level_ft,
	MAX(elevation_ft) AS max_water_level_ft,
	ROUND(AVG(elevation_ft),2) AS avg_water_level_ft,
	COUNT(*) as days
FROM lake_mead_daily_readings
GROUP BY EXTRACT (YEAR FROM observed_on)
ORDER BY EXTRACT (YEAR FROM observed_on) ASC;

--these are the two incomplete years 
SELECT *
FROM annual_summary
WHERE days NOT IN (365,366);
	