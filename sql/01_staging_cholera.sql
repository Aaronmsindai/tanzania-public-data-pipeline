CREATE OR REPLACE VIEW stg_cholera AS
SELECT
    region,
    district,
    ward,
    age,
    LOWER(TRIM(sex)) AS sex,
    LOWER(TRIM(occupation)) AS occupation,
    year,
    LOWER(TRIM(month)) AS month,
    LOWER(TRIM(diarrhea)) AS diarrhea,
    LOWER(TRIM(vomiting)) AS vomiting,
    LOWER(TRIM(severedehydration)) AS severe_dehydration,
    LOWER(TRIM(watersource)) AS water_source,
    rainfall,
    temp_mean,
    humidity,
    wind_spd,
    result AS cholera_positive
FROM raw_cholera;
