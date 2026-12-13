
-- Netflix Customer Churn Analysis
-- 00. Database Setup and Verification

-- Step 1: Create database
CREATE DATABASE IF NOT EXISTS netflix_analysis;

-- Step 2: Select database
USE netflix_analysis;

-- Step 3: Rename imported table
-- Run this only if the original table name has a trailing dot.
RENAME TABLE `netflix_customers.`
TO `netflix_customers`;

-- Step 4: Verify imported customer records
SELECT
    COUNT(*) AS total_customers
FROM netflix_customers;

-- Step 5: Preview customer records
SELECT *
FROM netflix_customers
LIMIT 10;
