SELECT
    subscription_type,
    payment_method,
    COUNT(*) AS total_customers,
    SUM(churned = 1) AS churned_customers,
    ROUND(
        SUM(churned = 1) * 100.0 / COUNT(*), 2
    ) AS churn_rate_percentage
FROM netflix_customers
GROUP BY
    subscription_type,
    payment_method
ORDER BY churn_rate_percentage DESC;