SELECT
    COUNT(*) AS total_customers,
    SUM(churned = 1) AS churned_customers,
    SUM(churned = 0) AS retained_customers,
    ROUND(
        SUM(churned = 1) * 100.0 / COUNT(*), 2
    ) AS churn_rate_percentage
FROM netflix_customers;