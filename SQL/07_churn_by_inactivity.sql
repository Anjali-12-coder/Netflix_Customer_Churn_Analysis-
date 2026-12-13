SELECT
    CASE
        WHEN last_login_days BETWEEN 0 AND 7 THEN '0-7 Days'
        WHEN last_login_days BETWEEN 8 AND 15 THEN '8-15 Days'
        WHEN last_login_days BETWEEN 16 AND 30 THEN '16-30 Days'
        ELSE '31+ Days'
    END AS inactivity_group,
    COUNT(*) AS total_customers,
    SUM(churned = 1) AS churned_customers,
    ROUND(
        SUM(churned = 1) * 100.0 / COUNT(*), 2
    ) AS churn_rate_percentage
FROM netflix_customers
GROUP BY inactivity_group
ORDER BY
    CASE inactivity_group
        WHEN '0-7 Days' THEN 1
        WHEN '8-15 Days' THEN 2
        WHEN '16-30 Days' THEN 3
        ELSE 4
    END;