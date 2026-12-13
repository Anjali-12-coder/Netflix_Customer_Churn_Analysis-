WITH subscription_churn AS (
    SELECT
        subscription_type,
        COUNT(*) AS total_customers,
        SUM(churned = 1) AS churned_customers,
        ROUND(
            SUM(churned = 1) * 100.0 / COUNT(*), 2
        ) AS churn_rate
    FROM netflix_customers
    GROUP BY subscription_type
)
SELECT
    subscription_type,
    total_customers,
    churned_customers,
    churn_rate,
    RANK() OVER (ORDER BY churn_rate DESC) AS churn_rank
FROM subscription_churn;