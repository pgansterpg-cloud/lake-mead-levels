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

--find the pools threshold crossing
--full pool = 1220
--shortage trigger = 1075
--minimum power pool = 950
--dead pool = 895
--interesting finds
--From full pool in 1941 until mid 2015, 
--the lake never once dropped below the shortage trigger
WITH threshold_crossing AS (
SELECT 
	observed_on,
	LAG(elevation_ft) OVER (ORDER BY observed_on) AS prev_elevation_ft,
	elevation_ft
FROM operational_readings
),
thresholds (level_ft, label) AS (
VALUES 
	(1220, 'full pool'),
	(1075, 'shortage trigger'),
	(950, 'minimum power pool'),
	(895, 'dead pool') 
)
SELECT 
	observed_on,
	elevation_ft, 
	prev_elevation_ft,
	label,
CASE 
	WHEN prev_elevation_ft > elevation_ft THEN 'fell below'
	ELSE 'rose above'
END AS direction 
FROM threshold_crossing
CROSS JOIN thresholds 
WHERE 
	(prev_elevation_ft > level_ft AND elevation_ft <= level_ft)
OR 
	(prev_elevation_ft < level_ft AND elevation_ft >= level_ft) 
ORDER BY observed_on;



