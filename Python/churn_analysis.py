
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =====================================
# 1. LOAD CLEANED DATASET
# =====================================

df = pd.read_csv("../data/netflix_cleaned.csv")

os.makedirs("../reports", exist_ok=True)

print("Netflix Churn Analysis Started!")
print("Dataset Shape:", df.shape)

# Validate churn column
if not set(df["churned"].dropna().unique()).issubset({0, 1}):
    raise ValueError("Churn column must contain only 0 and 1.")

# =====================================
# 2. OVERALL CHURN ANALYSIS
# =====================================

total_customers = len(df)
churned_customers = df["churned"].sum()
retained_customers = (df["churned"] == 0).sum()

churn_rate = df["churned"].mean() * 100

print("\n========== OVERALL CHURN ANALYSIS ==========")

print("Total Customers:", total_customers)
print("Churned Customers:", churned_customers)
print("Retained Customers:", retained_customers)
print(f"Overall Churn Rate: {churn_rate:.2f}%")

overall_summary = pd.DataFrame({
    "Metric": [
        "Total Customers",
        "Churned Customers",
        "Retained Customers",
        "Churn Rate (%)"
    ],
    "Value": [
        total_customers,
        churned_customers,
        retained_customers,
        round(churn_rate, 2)
    ]
})

overall_summary.to_csv(
    "../reports/overall_churn_summary.csv",
    index=False
)

# =====================================
# 3. CREATE CHURN ANALYSIS FUNCTION
# =====================================

def analyze_churn(column):

    print(f"\n========== CHURN BY {column.upper()} ==========")

    result = df.groupby(column).agg(
        total_customers=("churned", "count"),
        churned_customers=("churned", "sum"),
        churn_rate=("churned", "mean")
    )

    result["retained_customers"] = (
        result["total_customers"] - result["churned_customers"]
    )

    result["churn_rate"] = result["churn_rate"] * 100

    result = result.sort_values(
        by="churn_rate",
        ascending=False
    )

    print(result.round(2))

    return result

# =====================================
# 4. CHURN BY CUSTOMER CATEGORIES
# =====================================

categories = [
    "subscription_type",
    "payment_method",
    "gender",
    "region",
    "device",
    "favorite_genre"
]

for column in categories:

    result = analyze_churn(column)

    result.to_csv(
        f"../reports/churn_by_{column}.csv"
    )

    plt.figure(figsize=(9, 5))

    plt.bar(
        result.index.astype(str),
        result["churn_rate"],
        edgecolor="black"
    )

    plt.title(
        f"Churn Rate by {column.replace('_', ' ').title()}"
    )

    plt.xlabel(column.replace("_", " ").title())
    plt.ylabel("Churn Rate (%)")

    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()

    plt.savefig(
        f"../reports/churn_by_{column}.png"
    )

    plt.show()

# =====================================
# 5. CHURN BY AGE GROUP
# =====================================

df["age_group"] = pd.cut(
    df["age"],
    bins=[17, 25, 35, 45, 55, 65, 100],
    labels=[
        "18-25",
        "26-35",
        "36-45",
        "46-55",
        "56-65",
        "66+"
    ]
)

age_result = analyze_churn("age_group")

age_result.to_csv(
    "../reports/churn_by_age_group.csv"
)

plt.figure(figsize=(9, 5))

plt.bar(
    age_result.index.astype(str),
    age_result["churn_rate"],
    edgecolor="black"
)

plt.title("Customer Churn Rate by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Churn Rate (%)")

plt.tight_layout()
plt.savefig("../reports/churn_by_age_group.png")
plt.show()

# =====================================
# 6. CHURN BY WATCH HOURS
# =====================================

df["watch_hours_group"] = pd.cut(
    df["watch_hours"],
    bins=[-np.inf, 5, 10, 20, 40, np.inf],
    labels=[
        "0-5 Hours",
        "5-10 Hours",
        "10-20 Hours",
        "20-40 Hours",
        "40+ Hours"
    ]
)

watch_result = analyze_churn("watch_hours_group")

watch_result.to_csv(
    "../reports/churn_by_watch_hours.csv"
)

plt.figure(figsize=(9, 5))

plt.bar(
    watch_result.index.astype(str),
    watch_result["churn_rate"],
    edgecolor="black"
)

plt.title("Customer Churn Rate by Watch Hours")
plt.xlabel("Watch Hours Group")
plt.ylabel("Churn Rate (%)")

plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig("../reports/churn_by_watch_hours.png")
plt.show()

# =====================================
# 7. CHURN BY CUSTOMER INACTIVITY
# =====================================

df["login_activity_group"] = pd.cut(
    df["last_login_days"],
    bins=[-1, 7, 15, 30, 45, 60],
    labels=[
        "0-7 Days",
        "8-15 Days",
        "16-30 Days",
        "31-45 Days",
        "46-60 Days"
    ]
)

login_result = analyze_churn("login_activity_group")

login_result.to_csv(
    "../reports/churn_by_login_activity.csv"
)

plt.figure(figsize=(9, 5))

plt.bar(
    login_result.index.astype(str),
    login_result["churn_rate"],
    edgecolor="black"
)

plt.title("Customer Churn Rate by Last Login")
plt.xlabel("Days Since Last Login")
plt.ylabel("Churn Rate (%)")

plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig("../reports/churn_by_login_activity.png")
plt.show()

# =====================================
# 8. CHURN BY DAILY WATCH TIME
# =====================================

df["daily_watch_group"] = pd.cut(
    df["avg_watch_time_per_day"],
    bins=[-np.inf, 0.25, 0.5, 1, 2, np.inf],
    labels=[
        "0-0.25 Hours",
        "0.25-0.5 Hours",
        "0.5-1 Hour",
        "1-2 Hours",
        "2+ Hours"
    ]
)

daily_watch_result = analyze_churn("daily_watch_group")

daily_watch_result.to_csv(
    "../reports/churn_by_daily_watch_time.csv"
)

plt.figure(figsize=(9, 5))

plt.bar(
    daily_watch_result.index.astype(str),
    daily_watch_result["churn_rate"],
    edgecolor="black"
)

plt.title("Customer Churn by Average Daily Watch Time")
plt.xlabel("Average Daily Watch Time")
plt.ylabel("Churn Rate (%)")

plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig("../reports/churn_by_daily_watch_time.png")
plt.show()

# =====================================
# 9. CHURN BY MONTHLY FEE
# =====================================

df["monthly_fee_group"] = pd.qcut(
    df["monthly_fee"],
    q=4,
    duplicates="drop"
)

fee_result = analyze_churn("monthly_fee_group")

fee_result.to_csv(
    "../reports/churn_by_monthly_fee.csv"
)

plt.figure(figsize=(9, 5))

plt.bar(
    fee_result.index.astype(str),
    fee_result["churn_rate"],
    edgecolor="black"
)

plt.title("Customer Churn by Monthly Fee")
plt.xlabel("Monthly Fee Range")
plt.ylabel("Churn Rate (%)")

plt.xticks(rotation=20, ha="right")
plt.tight_layout()

plt.savefig("../reports/churn_by_monthly_fee.png")
plt.show()

# =====================================
# 10. FINAL SUMMARY
# =====================================

print("\n========== CHURN ANALYSIS COMPLETED ==========")

print("Total Customers:", total_customers)
print("Churned Customers:", churned_customers)
print(f"Overall Churn Rate: {churn_rate:.2f}%")

print("\nAll charts and CSV reports saved successfully!")
