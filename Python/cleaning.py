
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =====================================
# 1. LOAD DATASET
# =====================================

# Load Netflix Customer Churn Dataset

df = pd.read_csv("../data/netflix_customer_churn.csv")

print("Dataset Loaded Successfully!")
print("Dataset Shape:", df.shape)

print(df.head())


# =====================================
# 2. DATASET OVERVIEW
# =====================================

print("\nFirst 5 Records:")
print(df.head())

print("\nLast 5 Records:")
print(df.tail())

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe(include="all"))

print("\nColumn Names:")
print(df.columns.tolist())


# =====================================
# 3. MISSING VALUE ANALYSIS
# =====================================

print("\nMissing Values:")
print(df.isnull().sum())

missing_percentage = (df.isnull().sum() / len(df)) * 100

print("\nMissing Value Percentage:")
print(missing_percentage)


# =====================================
# 4. DUPLICATE ANALYSIS
# =====================================

print("\nDuplicate Records Before Cleaning:")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("Duplicate Records After Cleaning:")
print(df.duplicated().sum())


# =====================================
# 5. HANDLE MISSING VALUES
# =====================================

numerical_columns = df.select_dtypes(include=np.number).columns

categorical_columns = df.select_dtypes(include=["object", "category"]).columns

for col in numerical_columns:
    if df[col].isnull().sum() > 0:
        df[col] = df[col].fillna(df[col].median())

for col in categorical_columns:
    if df[col].isnull().sum() > 0:
        mode_value = df[col].mode()

        if not mode_value.empty:
            df[col] = df[col].fillna(mode_value[0])

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())


# =====================================
# 6. DATA TYPE CHECKING
# =====================================

print("\nData Types:")
print(df.dtypes)


# =====================================
# 7. OUTLIER DETECTION
# =====================================

print("\nOutlier Analysis:")

for col in numerical_columns:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[col] < lower_limit) |
        (df[col] > upper_limit)
    ]

    print(f"{col}: {len(outliers)} outliers")

# =====================================
# 8. ADDITIONAL DATA VALIDATION
# =====================================

# Check duplicate customer IDs
print("\nDuplicate Customer IDs:")
print(df["customer_id"].duplicated().sum())

# Check churn values
print("\nChurn Status Values:")
print(df["churned"].value_counts())

# Check invalid age values
print("\nInvalid Age Records:")
print(df[(df["age"] < 18) | (df["age"] > 100)])

# Investigate unusually high daily watch time
print("\nHigh Daily Watch Time Records:")
print(df[df["avg_watch_time_per_day"] > 24][
    ["customer_id", "avg_watch_time_per_day"]
])

# Check negative values
print("\nNegative Values:")
for col in df.select_dtypes(include=np.number).columns:
    print(col, (df[col] < 0).sum())



# =====================================
# 8. SAVE CLEANED DATASET
# =====================================

df.to_csv("../data/netflix_cleaned.csv", index=False)

print("\nCleaned Dataset Saved Successfully")

print("Final Dataset Shape:", df.shape)

print("\nData Cleaning Completed")
