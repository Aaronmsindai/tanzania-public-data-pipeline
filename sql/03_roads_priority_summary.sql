CREATE OR REPLACE VIEW roads_priority_summary AS
SELECT
    adm2_name AS district,
    COUNT(*) AS segments,
    ROUND(SUM(length_km), 2) AS total_length_km,
    ROUND(AVG(priority_score), 3) AS mean_priority_score,
    MAX(priority_score) AS max_priority_score
FROM raw_roads
GROUP BY adm2_name
ORDER BY mean_priority_score DESC;
