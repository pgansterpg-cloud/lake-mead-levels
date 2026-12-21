CREATE TABLE lake_mead_daily_readings (
    observed_on DATE PRIMARY KEY, 
    elevation_ft NUMERIC(6,2) NOT NULL, 
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now(), 
    CONSTRAINT elevation_within_physical_range CHECK (elevation_ft BETWEEN 500 AND 1300) 
);