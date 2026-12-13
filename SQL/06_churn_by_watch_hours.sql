SELECT
    CASE
        WHEN watch_hours <= 5 THEN '0-5 Hours'
        WHEN watch_hours <= 10 THEN '5-10 Hours'
        WHEN watch_hours <= 20 THEN '10-20 Hours'
        WHEN watch_hours <= 40 THEN '20-40 Hours'
        ELSE '40+ Hours'
    END AS watch_hours_group,
    COUNT(*) AS total_customers,
    SUM(churned = 1) AS churned_customers,
    ROUND(
        SUM(churned = 1) * 100.0 / COUNT(*), 2
    ) AS churn_rate_percentage
FROM netflix_customers
GROUP BY watch_hours_group
ORDER BY
    CASE watch_hours_group
        WHEN '0-5 Hours' THEN 1
        WHEN '5-10 Hours' THEN 2
        WHEN '10-20 Hours' THEN 3
        WHEN '20-40 Hours' THEN 4
        ELSE 5
    END;