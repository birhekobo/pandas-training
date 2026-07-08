// ============================================================
// Chapter 7 — Data Cleaning
// ============================================================

#import "../common.typ": *

= Data Cleaning

Real-world data is messy. This chapter covers the essential techniques for cleaning and preparing data for analysis.

== Handling Missing Values

=== Detecting Missing Values

#codeblock[
```python
import pandas as pd
import numpy as np

df = pd.read_csv("messy_data.csv")

print(df.isna().sum())          # count NaN per column
print(df.isna().mean() * 100)   # percentage
print(df.isna().sum().sum())    # total NaN in DataFrame
```
]

=== Dropping Missing Values

#codeblock[
```python
# Drop rows with any NaN
df_dropped = df.dropna()

# Drop rows where all values are NaN
df_dropped = df.dropna(how="all")

# Drop rows where specific columns are NaN
df_dropped = df.dropna(subset=["email", "phone"])

# Drop columns with too many missing
df_clean = df.dropna(thresh=len(df) * 0.7, axis=1)  # drop if >30% missing
```
]

=== Filling Missing Values

#codeblock[
```python
# Fill with a constant value
df["age"].fillna(0, inplace=True)
df["age"] = df["age"].fillna(0)

# Fill with mean / median / mode
df["age"] = df["age"].fillna(df["age"].mean())
df["salary"] = df["salary"].fillna(df["salary"].median())
df["category"] = df["category"].fillna(df["category"].mode()[0])

# Forward fill / backward fill
df["value"] = df["value"].ffill()     # last valid observation forward
df["value"] = df["value"].bfill()     # next valid observation backward

# Interpolation
df["value"] = df["value"].interpolate(method="linear")
```
]

#note[The choice of filling strategy depends on the data type and context. Forward-fill is appropriate for time-series, mean-fill for normally distributed numeric data, and mode-fill for categorical data.]

=== Advanced Missing Value Handling

#codeblock[
```python
# Fill grouped by another column
df["age"] = df.groupby("city")["age"].transform(lambda x: x.fillna(x.median()))

# Using sklearn's IterativeImputer
from sklearn.experimental import enable_iterative_imputer
from sklearn.impute import IterativeImputer

imputer = IterativeImputer(max_iter=10, random_state=42)
df_imputed = pd.DataFrame(
    imputer.fit_transform(df[["age", "salary", "experience"]]),
    columns=["age", "salary", "experience"],
)
```
]

== Handling Duplicates

#codeblock[
```python
# Identify duplicates
print(df.duplicated().sum())
print(df.duplicated(subset=["user_id"]).sum())

# Inspect before dropping
dup_mask = df.duplicated(subset=["user_id"], keep=False)
print(df[dup_mask].sort_values("user_id"))

# Drop duplicates
df = df.drop_duplicates()
df = df.drop_duplicates(subset=["user_id"], keep="last")

# Keep first occurrence
df = df.drop_duplicates(subset=["user_id"], keep="first")
```
]

== Handling Outliers

=== Detection

#codeblock[
```python
# IQR method
Q1 = df["price"].quantile(0.25)
Q3 = df["price"].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df[(df["price"] < lower_bound) | (df["price"] > upper_bound)]
print(f"Outliers: {len(outliers)} rows")

# Z-score method
from scipy import stats
z_scores = stats.zscore(df["price"])
outliers = df[abs(z_scores) > 3]
print(f"Outliers: {len(outliers)} rows")
```
]

=== Treatment

#codeblock[
```python
# Cap / Winsorize
df["price"] = df["price"].clip(lower=lower_bound, upper=upper_bound)

# Remove
df_clean = df[(df["price"] >= lower_bound) & (df["price"] <= upper_bound)]

# Log transform (for right-skewed data)
df["price_log"] = np.log1p(df["price"])
```
]

== String Cleaning

#codeblock[
```python
# Whitespace
df["name"] = df["name"].str.strip()
df["name"] = df["name"].str.lstrip()
df["name"] = df["name"].str.rstrip()

# Case conversion
df["email"] = df["email"].str.lower()
df["name"] = df["name"].str.title()

# Replace substrings
df["phone"] = df["phone"].str.replace(r"[\\\\-\\\\(\\\\)\\s]", "", regex=True)

# Check for patterns
has_email = df["contact"].str.contains(r"@", na=False)
print(has_email.value_counts())

# Split columns
df[["first_name", "last_name"]] = df["full_name"].str.split(" ", n=1, expand=True)

# Extract patterns
df["area_code"] = df["phone"].str.extract(r"(\\d{3})")

# Remove non-ASCII characters
df["text"] = df["text"].str.encode("ascii", "ignore").str.decode("ascii")
```
]

== Type Conversion

#codeblock[
```python
# Numeric conversion
df["price"] = pd.to_numeric(df["price"], errors="coerce")

# Date conversion
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="coerce")

# Category conversion
df["status"] = df["status"].astype("category")

# Boolean conversion
df["is_active"] = df["is_active"].map({"yes": True, "no": False})
```
]

#warning[Always use #ic("errors='coerce'") when converting types in real data — it converts problematic values to #ic("NaN") instead of crashing your pipeline.]

== Working with Dates

#codeblock[
```python
# Common date parsing issues
df["date"] = pd.to_datetime(df["date"], dayfirst=True)  # European format
df["date"] = pd.to_datetime(df["date"] + " " + df["time"])

# Extract date components
df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["day"] = df["date"].dt.day
df["dayofweek"] = df["date"].dt.dayofweek  # Monday=0
df["quarter"] = df["date"].dt.quarter
df["is_weekend"] = df["date"].dt.weekday >= 5
```
]

== Cleaning Pipeline Example

#codeblock[
```python
def clean_sales_data(df):
    \"\"\"Complete data cleaning pipeline.\"\"\"
    df = df.copy()

    # 1. Drop fully empty rows/columns
    df = df.dropna(how="all").dropna(how="all", axis=1)

    # 2. Standardise column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace(r"[^a-z0-9_]", "", regex=True)
    )

    # 3. Type conversion
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce").astype("Int64")

    # 4. Handle missing values
    df["price"] = df.groupby("category")["price"].transform(
        lambda x: x.fillna(x.median())
    )
    df["quantity"] = df["quantity"].fillna(0)

    # 5. Remove invalid rows
    df = df[df["price"] > 0]
    df = df.dropna(subset=["date"])

    # 6. Remove outliers in price
    q1, q3 = df["price"].quantile([0.25, 0.75])
    iqr = q3 - q1
    df = df[(df["price"] >= q1 - 1.5 * iqr) & (df["price"] <= q3 + 1.5 * iqr)]

    # 7. String cleaning
    df["product"] = df["product"].str.strip().str.title()

    # 8. Deduplicate
    df = df.drop_duplicates(subset=["order_id"])

    # 9. Reset index
    df = df.reset_index(drop=True)

    return df

df_clean = clean_sales_data(pd.read_csv("sales.csv"))
```
]

#tip[Encapsulate your cleaning logic in a function with a single #ic("df = df.copy()") at the top. This prevents the function from mutating the caller's DataFrame.]

== Summary

| Task | Key Functions |
|---|---|
| Detect missing | #ic("df.isna()") |
| Drop missing | #ic("df.dropna()") |
| Fill missing | #ic("df.fillna()"), #ic("df.ffill()"), #ic("df.interpolate()") |
| Remove duplicates | #ic("df.drop_duplicates()") |
| Handle outliers | IQR / Z-score + #ic("df.clip()") or removal |
| Clean strings | #ic("df.str.strip()"), #ic("df.str.replace()"), #ic("df.str.extract()") |
| Convert types | #ic("pd.to_numeric()"), #ic("pd.to_datetime()"), #ic(".astype()") |

== Exercises

1. Load a dataset and identify all columns with missing values. For each, decide on an appropriate fill strategy.
2. Write a function that detects and caps outliers using the IQR method.
3. Use #ic("pd.to_datetime()") to parse a column with mixed date formats.
4. Clean a column of phone numbers to a consistent international format.
5. Build a reusable cleaning pipeline for a dataset of your choice.
6. Compare memory usage of #ic("Int64") vs #ic("int64") for a column with missing integers.
