
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =====================================
# 1. LOAD CLEANED DATASET
# =====================================

df = pd.read_csv("../data/netflix_cleaned.csv")

print("Dataset Loaded Successfully!")
print("Dataset Shape:", df.shape)

# =====================================
# 2. BASIC DATA ANALYSIS
# =====================================

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe(include="all"))

# =====================================
# 3. NUMERICAL COLUMN ANALYSIS
# =====================================

numeric_columns = df.select_dtypes(include=np.number)

print("\nNumerical Column Summary:")
print(numeric_columns.describe())

# =====================================
# 4. CATEGORICAL COLUMN ANALYSIS
# =====================================

categorical_columns = df.select_dtypes(
    include=["object", "category"]
)

for col in categorical_columns.columns:
    print(f"\nValue Counts for {col}:")
    print(df[col].value_counts())

# =====================================
# 5. CUSTOMER CHURN DISTRIBUTION
# =====================================

print("\nChurn Distribution:")
print(df["churned"].value_counts())

churn_counts = df["churned"].value_counts()

plt.figure(figsize=(7, 5))
plt.bar(churn_counts.index.astype(str), churn_counts.values)

plt.title("Customer Churn Distribution")
plt.xlabel("Churn Status")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.show()

# =====================================
# 6. NUMERICAL FEATURE DISTRIBUTION
# =====================================

for col in numeric_columns.columns:

    plt.figure(figsize=(7, 4))

    plt.hist(df[col].dropna(), bins=20, edgecolor="black")

    plt.title(f"Distribution of {col}")
    plt.xlabel(col)
    plt.ylabel("Frequency")

    plt.tight_layout()
    plt.show()

# =====================================
# 7. CORRELATION ANALYSIS
# =====================================

correlation = numeric_columns.corr()

print("\nCorrelation Matrix:")
print(correlation)

plt.figure(figsize=(12, 8))

plt.imshow(correlation, cmap="coolwarm", interpolation="nearest")
plt.colorbar()

plt.xticks(
    range(len(correlation.columns)),
    correlation.columns,
    rotation=90
)

plt.yticks(
    range(len(correlation.columns)),
    correlation.columns
)

plt.title("Feature Correlation Matrix")
plt.tight_layout()
plt.show()

# =====================================
# 8. SAVE EDA SUMMARY
# =====================================

numeric_columns.describe().to_csv(
    "../reports/numerical_summary.csv"
)

print("\nEDA Completed Successfully!")
