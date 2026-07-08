// ============================================================
// Chapter 6 — Data Inspection
// ============================================================

#import "../common.typ": *

= Data Inspection

Before analysing data, you must understand it. This chapter covers the tools pandas provides for inspecting, summarising, and exploring a dataset.

== First Look

#codeblock[
```python
import pandas as pd
df = pd.read_csv("sales.csv")

# First/last rows
print(df.head())     # first 5 rows
print(df.head(10))   # first 10
print(df.tail())     # last 5 rows
print(df.sample(5))  # random 5 rows
```
]

=== Info

#ic("df.info()") provides a concise summary of the DataFrame — column names, non-null counts, and data types:

#codeblock[
```python
print(df.info())
# Output:
# <class 'pandas.core.frame.DataFrame'>
# RangeIndex: 10000 entries, 0 to 9999
# Data columns (total 8 columns):
#  #   Column       Non-Null Count  Dtype
# ---  ------       --------------  -----
#  0   order_id     10000 non-null  int64
#  1   date         10000 non-null  object
#  2   customer_id  9985 non-null   float64
#  3   product      10000 non-null  object
#  4   category     10000 non-null  object
#  5   price        10000 non-null  float64
#  6   quantity     10000 non-null  int64
#  7   revenue      9990 non-null   float64
# dtypes: float64(3), int64(2), object(3)
# memory usage: 625.1+ KB
```
]

#note[Non-null counts lower than the total rows reveal missing values. The #ic("Dtype") column shows inferred types — check that dates are #ic("datetime64") and categories are #ic("category") or #ic("object").]

=== Describe

#ic("df.describe()") generates summary statistics for numeric columns:

#codeblock[
```python
print(df.describe())
#          price     quantity       revenue
# count  10000.00  10000.0000    9990.00000
# mean      49.95      2.5000     124.87500
# std       28.87      1.4420      87.65400
# min       10.00      1.0000      10.00000
# 25%       25.00      1.0000      50.00000
# 50%       50.00      2.0000     100.00000
# 75%       75.00      4.0000     200.00000
# max       99.00     10.0000     990.00000
```
]

Include categorical data:
#codeblock[
```python
print(df.describe(include="object"))
print(df.describe(include="all"))
```
]

== Column-Level Inspection

#codeblock[
```python
# Unique values
print(df["category"].unique())            # array of unique values
print(df["category"].nunique())            # count of unique values
print(df["category"].value_counts())       # frequency table

# Most/least common
print(df["category"].value_counts().head(3))
print(df["category"].value_counts().tail(3))

# Value counts with percentages
vc = df["category"].value_counts(normalize=True) * 100
print(vc)

# Column metadata
print(df["category"].dtype)
print(df["category"].memory_usage(deep=True))
```
]

== Missing Value Analysis

#codeblock[
```python
# Count missing per column
print(df.isna().sum())

# Percentage missing
print(df.isna().mean() * 100)

# Rows with any missing
print(df[df.isna().any(axis=1)])

# Columns with missing
missing_cols = df.columns[df.isna().any()].tolist()
print(missing_cols)

# Visualise missing (requires missingno)
import missingno as msno
msno.matrix(df)
```
]

#tip[The #ic("missingno") library (#ic("pip install missingno")) provides visual missing-value diagnostics. It is invaluable for quickly spotting missing-data patterns.]

== Unique and Duplicate Values

#codeblock[
```python
# Check for duplicates
print(df.duplicated().sum())               # count duplicate rows
print(df.duplicated(subset=["order_id"]).sum())  # duplicates in a key column

# View duplicates
print(df[df.duplicated(keep=False)])        # keep=False shows all occurrences

# Drop duplicates
df_clean = df.drop_duplicates()
df_clean = df.drop_duplicates(subset=["order_id"], keep="last")
```
]

== Data Types and Memory Usage

#codeblock[
```python
# Memory usage by column
print(df.memory_usage(deep=True))

# Total memory
print(f"{df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")

# Optimise types (downcast)
df["price"] = pd.to_numeric(df["price"], downcast="float")
df["quantity"] = pd.to_numeric(df["quantity"], downcast="integer")
df["category"] = df["category"].astype("category")

print(f"{df.memory_usage(deep=True).sum() / 1024**2:.2f} MB after optimisation")
```
]

#note[Downcasting numeric columns and converting strings to #ic("category") can reduce memory usage by 50-90%. This is especially important for large datasets.]

== Statistical Distributions

#codeblock[
```python
# Skewness and kurtosis
print(df["price"].skew())   # symmetry of the distribution
print(df["price"].kurt())   # tailedness

# Quantiles
print(df["price"].quantile([0.25, 0.5, 0.75, 0.95]))

# Value ranges
print(df["price"].min(), df["price"].max())
print(df["price"].idxmin(), df["price"].idxmax())  # index of min/max
```
]

== Quick Visualisation

#codeblock[
```python
import matplotlib.pyplot as plt

# Histogram
df["price"].hist(bins=50)
plt.title("Price Distribution")
plt.show()

# Box plot
df.boxplot(column="price", by="category")
plt.show()

# Correlation matrix
print(df.select_dtypes(include="number").corr())

# Heatmap
import seaborn as sns
sns.heatmap(df.select_dtypes(include="number").corr(), annot=True)
plt.show()
```
]

== Custom Aggregations

#codeblock[
```python
# Summary of specific columns
print(df[["price", "revenue"]].agg(["min", "max", "mean", "std"]))

# Per-column custom aggregations
summary = df.agg({
    "price": ["min", "max", "mean"],
    "quantity": ["sum", "mean"],
    "category": ["nunique", lambda x: x.mode()[0]],
})
print(summary)
```
]

== Profiling with Pandas-Profiling

#codeblock[
```python
# pip install ydata-profiling
from ydata_profiling import ProfileReport

profile = ProfileReport(df, title="Sales Data Profile")
profile.to_file("report.html")  # interactive HTML report
```
]

#warning[Pandas-profiling (now ydata-profiling) generates a comprehensive report with distributions, correlations, missing values, and alerts. It is very useful for initial exploration but may be slow on large datasets.]

== Summary

- #ic("df.info()") and #ic("df.describe()") provide quick overviews.
- #ic("value_counts()") reveals categorical distributions.
- #ic("isna()") and #ic("duplicated()") detect data quality issues.
- Memory optimisation (downcasting, category dtype) is essential for large data.
- Visual exploration (histograms, box plots, correlation matrices) uncovers patterns.

== Exercises

1. Load a dataset of your choice. Use #ic("df.info()") and #ic("df.describe()") to summarise it.
2. Find which columns have missing values and what percentage is missing.
3. Use #ic("value_counts()") to examine every categorical column.
4. Downcast numeric columns and convert object columns to #ic("category"). Compare memory usage before and after.
5. Generate a correlation matrix and identify the three strongest correlations.
6. Create a profile report with ydata-profiling and identify three alerts or warnings it generates.
