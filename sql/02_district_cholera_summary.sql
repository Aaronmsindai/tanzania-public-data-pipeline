CREATE OR REPLACE VIEW district_cholera_summary AS
SELECT
    district,
    COUNT(*) AS total_cases,
    SUM(cholera_positive) AS positive_cases,
    ROUND(AVG(cholera_positive) * 100, 2) AS positivity_rate_pct,
    ROUND(AVG(rainfall), 2) AS avg_rainfall,
    ROUND(AVG(humidity), 2) AS avg_humidity
FROM stg_cholera
GROUP BY district
ORDER BY positivity_rate_pct DESC;
