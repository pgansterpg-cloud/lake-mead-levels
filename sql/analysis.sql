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