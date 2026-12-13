SELECT
    churned,
    COUNT(*) AS total_customers,
    ROUND(SUM(monthly_fee), 2) AS total_monthly_fee,
    ROUND(AVG(monthly_fee), 2) AS average_monthly_fee
FROM netflix_customers
GROUP BY churned;