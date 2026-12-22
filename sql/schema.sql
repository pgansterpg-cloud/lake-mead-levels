CREATE TABLE lake_mead_daily_readings (
    observed_on DATE PRIMARY KEY, 
    elevation_ft NUMERIC(6,2) NOT NULL, 
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(), 
    CONSTRAINT elevation_within_physical_range CHECK (elevation_ft BETWEEN 500 AND 1300) 
);

--Create a view of the annual summary 
CREATE OR REPLACE VIEW annual_summary AS(
	SELECT
	EXTRACT (YEAR FROM (observed_on)) AS year,
	MIN(elevation_ft) AS min_water_level_ft,
	MAX(elevation_ft) AS max_water_level_ft,
	ROUND(AVG(elevation_ft),2) AS avg_water_level_ft,
	COUNT(*) as days
FROM lake_mead_daily_readings
GROUP BY EXTRACT (YEAR FROM observed_on)
);
