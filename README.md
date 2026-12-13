# Netflix Customer Churn Analysis

## Project Overview

This project analyses customer churn patterns using a sample Netflix customer dataset containing 5,000 customer records. The objective is to identify customer segments associated with higher churn, understand engagement patterns, and present actionable business insights through an interactive Power BI dashboard.

The project follows an end-to-end data analytics workflow using Python, SQL, and Power BI.

## Business Objectives

- Measure the overall customer churn rate.
- Identify subscription plans with higher churn.
- Analyse churn across different payment methods.
- Understand the relationship between viewing activity and customer churn.
- Examine the impact of login inactivity.
- Compare churn across age groups, regions, and devices.
- Develop data-driven customer retention recommendations.

## Dataset Information

- **Dataset:** Netflix Customer Churn Dataset
- **Source:** [Kaggle – Netflix Customer Churn Dataset](https://www.kaggle.com/datasets/abdulwadood11220/netflix-customer-churn-dataset)
- **Total Records:** 5,000
- **Total Columns:** 14

### Key Columns

| Column | Description |
|---|---|
| customer_id | Unique customer identifier |
| age | Customer age |
| gender | Customer gender |
| subscription_type | Basic, Standard, Premium |
| watch_hours | Monthly viewing hours |
| last_login_days | Days since last login |
| region | Customer region |
| device | Device used for streaming |
| monthly_fee | Monthly subscription fee |
| churned | Churn status (0 or 1) |
| payment_method | Customer payment method |
| number_of_profiles | Number of profiles |
| avg_watch_time_per_day | Average daily viewing time |
| favorite_genre | Preferred content genre |

*Note: This is a sample dataset and does not represent actual Netflix customer records.*

## Tools & Technologies

- **Python:** Data cleaning, exploratory data analysis, and churn analysis.
- **Pandas & NumPy:** Data manipulation and processing.
- **Matplotlib & Seaborn:** Data visualization.
- **MySQL:** Data querying and business analysis.
- **Power BI:** Interactive dashboard development.
- **DAX:** KPI calculations and measures.
- **VS Code:** Python development.
- **MySQL Workbench:** SQL analysis.

## Project Workflow

### 1. Data Cleaning – Python

- Loaded and inspected the dataset.
- Checked for missing values and duplicate records.
- Reviewed data types and numerical distributions.
- Identified potential outliers.
- Exported the cleaned dataset for further analysis.

### 2. Exploratory Data Analysis – Python

Performed exploratory analysis to understand:

- Customer distribution.
- Subscription type distribution.
- Payment method distribution.
- Customer engagement patterns.
- Overall churn distribution.
- Relationships between customer attributes and churn.

### 3. SQL Analysis – MySQL

Performed business-focused SQL analysis using:

- Aggregate functions.
- GROUP BY and ORDER BY.
- CASE statements.
- Common Table Expressions (CTEs).
- Window functions.
- Conditional calculations.

Analysed churn by subscription type, payment method, region, age group, watch hours, login inactivity, and device.

### 4. Power BI Dashboard

Developed an interactive dashboard containing:

**KPI Cards**
- Total Customers
- Churned Customers
- Retained Customers
- Churn Rate

**Visualizations**
- Churn by Subscription Plan
- Churn Rate by Payment Method
- Churn Rate by Region
- Churn Rate by Age Group
- Churn Rate by Monthly Watch Hours
- Churn Rate by Login Inactivity
- Churn Rate by Device
- Customer Distribution by Subscription Type

**Interactive Filters**
- Subscription Plan
- Region
- Device

## Key Findings

### Overall Customer Churn

| Metric | Result |
|---|---:|
| Total Customers | 5,000 |
| Churned Customers | 2,515 |
| Retained Customers | 2,485 |
| Overall Churn Rate | 50.30% |

### 1. Churn by Subscription Type

| Subscription | Churn Rate |
|---|---:|
| Basic | 61.83% |
| Standard | 45.44% |
| Premium | 43.71% |

Basic subscribers have the highest churn rate.

### 2. Churn by Payment Method

| Payment Method | Churn Rate |
|---|---:|
| Crypto | 59.70% |
| Gift Card | 57.79% |
| PayPal | 47.08% |
| Debit Card | 43.69% |
| Credit Card | 43.58% |

Crypto and Gift Card users show comparatively higher churn.

### 3. Churn by Monthly Watch Hours

| Watch Hours | Churn Rate |
|---|---:|
| 0–5 | 83.95% |
| 5–10 | 44.35% |
| 10–20 | 40.02% |
| 20–40 | 5.49% |
| 40+ | 0.58% |

Customers with lower viewing activity show substantially higher churn.

### 4. Churn by Login Inactivity

| Login Inactivity | Churn Rate |
|---|---:|
| 0–7 Days | 13.38% |
| 8–15 Days | 27.05% |
| 16–30 Days | 32.22% |
| 31+ Days | 75.09% |

Customers inactive for more than 31 days have the highest churn rate.

### 5. Other Findings

- The 46–55 age group has the highest churn rate at 54.52%.
- Regional churn rates are relatively similar.
- Device-wise churn rates are relatively similar.
- Demographic and device attributes show less variation than engagement-related attributes.

## Business Recommendations

Based on the analysis, the following actions could be tested:

1. **Improve Customer Onboarding:** Introduce personalized onboarding and content recommendations for customers with low viewing activity.
2. **Re-engagement Campaigns:** Send personalized notifications and content suggestions to customers who have not logged in recently.
3. **Basic Plan Retention:** Investigate the reasons behind higher churn among Basic subscribers and test targeted retention offers.
4. **Payment Method Analysis:** Investigate renewal and payment experiences among Crypto and Gift Card users.
5. **Engagement Monitoring:** Track viewing hours and login inactivity to identify potentially at-risk customer segments.

These recommendations are hypotheses based on observed associations, not proven causes of churn.

## Project Structure

```text
Netflix-Customer-Churn-Analysis/
│
├── data/
│   ├── netflix_customer_churn.csv
│   └── netflix_cleaned.csv
│
├── python/
│   ├── cleaning.py
│   ├── EDA.py
│   └── churn_analysis.py
│
├── sql/
│   ├── 00_database_setup_and_verification.sql
│   ├── 01_overall_churn.sql
│   ├── 02_churn_by_subscription.sql
│   ├── 03_churn_by_payment.sql
│   └── ...
│
├── reports/
│   ├── visualizations/
│   └── analysis_outputs/
│
├── dashboard/
│   └── netflix_churn_dashboard.pbix
│
└── README.md
```

*Update the SQL filenames and dashboard folder to match the files you actually upload to GitHub.*

## How to Run the Project

### Python Analysis

1. Clone the repository.
2. Install the required Python libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

3. Run the Python scripts:

```bash
python cleaning.py
python EDA.py
python churn_analysis.py
```

### SQL Analysis

1. Open MySQL Workbench.
2. Create the `netflix_analysis` database.
3. Import the cleaned CSV into a table named `netflix_customers`.
4. Execute the SQL scripts to reproduce the business analysis.

### Power BI Dashboard

1. Open `netflix_churn_dashboard.pbix` using Power BI Desktop.
2. If necessary, update the data source path.
3. Refresh the dataset.
4. Explore the dashboard using the available filters.

## Conclusion

This project demonstrates an end-to-end data analytics workflow, from raw data cleaning and exploratory analysis to SQL-based business insights and interactive Power BI reporting.

The analysis highlights customer engagement, subscription type, payment method, and login inactivity as important factors associated with customer churn.

**Skills Demonstrated:** Python, SQL, MySQL, Power BI, DAX, Data Cleaning, EDA, Data Visualization, Business Analysis, and Data Storytelling.
