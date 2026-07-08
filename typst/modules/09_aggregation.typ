// ============================================================
// Chapter 9 — Aggregation and Grouping
// ============================================================

#import "../common.typ": *

= Aggregation and Grouping

Group-by operations — split, apply, combine — are the heart of data analysis. This chapter covers the #ic("groupby") API, aggregation functions, pivot tables, and cross-tabulations.

== The Split-Apply-Combine Pattern

The group-by operation follows three steps:

1. *Split* the DataFrame into groups based on a key
2. *Apply* a function to each group independently
3. *Combine* the results into a new DataFrame

== Basic GroupBy

#codeblock[
```python
import pandas as pd
import numpy as np

df = pd.read_csv("sales.csv")

# Single group key, single aggregation
result = df.groupby("category")["revenue"].sum()
print(result)

# Multiple aggregate functions
result = df.groupby("category")["revenue"].agg(["sum", "mean", "count", "std"])
print(result)

# Rename the resulting columns
result = df.groupby("category")["revenue"].agg(
    total_revenue="sum",
    avg_revenue="mean",
    num_orders="count",
)
print(result)
```
]

=== Multiple Group Keys

#codeblock[
```python
# Group by two columns
result = df.groupby(["category", "region"])["revenue"].sum()
print(result)

# Unstack for a cleaner view
result = df.groupby(["category", "region"])["revenue"].sum().unstack()
print(result)
```
]

=== Aggregating Multiple Columns

#codeblock[
```python
# Different aggregations for different columns
result = df.groupby("category").agg({
    "revenue": ["sum", "mean"],
    "quantity": "sum",
    "price": "mean",
    "order_id": "count",
})
print(result)

# Flatten multi-level columns
result.columns = ["_".join(col).strip() for col in result.columns]
print(result)
```
]

#note[When you pass a dict to #ic(".agg()"), each column gets its own list of functions. The result has a MultiIndex in the columns, which you may want to flatten afterwards.]

== Named Aggregation

#codeblock[
```python
result = df.groupby("category").agg(
    total_revenue=("revenue", "sum"),
    avg_revenue=("revenue", "mean"),
    total_qty=("quantity", "sum"),
    unique_products=("product", "nunique"),
    avg_price=("price", "mean"),
).reset_index()
print(result)
```
]

#tip[Named aggregation (#ic(".agg(name=(col, func))")) produces a flat column index directly. It is the most readable and recommended approach.]

== Custom Aggregation Functions

#codeblock[
```python
# Custom function
def range_func(x):
    return x.max() - x.min()

result = df.groupby("category")["price"].agg(["min", "max", range_func])
result = result.rename(columns={"range_func": "price_range"})
print(result)

# Multiple custom functions
def iqr(x):
    return x.quantile(0.75) - x.quantile(0.25)

def cv(x):
    return x.std() / x.mean() * 100

result = df.groupby("category")["price"].agg(
    avg_price="mean",
    price_iqr=iqr,
    price_cv=cv,
)
print(result)
```
]

== Transform

#ic(".transform()") returns a DataFrame/Series with the same shape as the original, with group-wise computations broadcast back:

#codeblock[
```python
# Add mean revenue per category as a new column
df["category_avg_revenue"] = df.groupby("category")["revenue"].transform("mean")

# Percentage of category total
df["pct_of_category"] = (
    df["revenue"] / df.groupby("category")["revenue"].transform("sum") * 100
)

# Fill missing values with group mean
df["price"] = df.groupby("category")["price"].transform(
    lambda x: x.fillna(x.mean())
)

# Rank within group
df["rank_in_category"] = df.groupby("category")["revenue"].rank(ascending=False)
```
]

== Filter

#ic(".filter()") keeps entire groups based on a group-wise condition:

#codeblock[
```python
# Keep only categories with at least 100 orders
result = df.groupby("category").filter(lambda x: len(x) >= 100)

# Keep categories with total revenue > 10,000
result = df.groupby("category").filter(lambda x: x["revenue"].sum() > 10000)

# Keep categories where avg price > 50
result = df.groupby("category").filter(lambda x: x["price"].mean() > 50)
```
]

== Pivot Tables

Pandas' #ic("pivot_table()") is the equivalent of Excel pivot tables or R's #ic("dcast"):

#codeblock[
```python
# Simple pivot table
pivot = pd.pivot_table(
    df,
    values="revenue",
    index="category",
    columns="region",
    aggfunc="sum",
    fill_value=0,
)
print(pivot)

# Multi-level pivot
pivot = pd.pivot_table(
    df,
    values="revenue",
    index=["category", "region"],
    columns="quarter",
    aggfunc=["sum", "mean"],
    fill_value=0,
    margins=True,       # add row/column totals
    margins_name="Total",
)
print(pivot)
```
]

== Cross-Tabulation

#ic("pd.crosstab()") computes frequency tables:

#codeblock[
```python
# Basic frequency table
ct = pd.crosstab(df["category"], df["region"])
print(ct)

# With margins (totals)
ct = pd.crosstab(df["category"], df["region"], margins=True)

# With values and aggregation
ct = pd.crosstab(
    df["category"],
    df["region"],
    values=df["revenue"],
    aggfunc="mean",
)

# Normalise
ct = pd.crosstab(df["category"], df["region"], normalize="index")  # row %
ct = pd.crosstab(df["category"], df["region"], normalize="columns")  # col %
```
]

== Binning / Bucketing

#codeblock[
```python
# Create price bins
df["price_bin"] = pd.cut(df["price"], bins=[0, 25, 50, 75, 100], labels=["0-25", "25-50", "50-75", "75-100"])

# Equal-frequency bins (quantile-based)
df["qty_bin"] = pd.qcut(df["quantity"], q=4, labels=["Q1", "Q2", "Q3", "Q4"])

# Group by bins
result = df.groupby("price_bin", observed=False)["revenue"].agg(["sum", "count"])
print(result)
```
]

#warning[When #ic("observed=False") in #ic("groupby"), pandas includes all categories even if they don't appear in the data. This is helpful for consistent reporting but can slow down grouping on high-cardinality columns.]

== Window Functions

=== Rolling Windows

#codeblock[
```python
# Rolling mean (7-day window)
df["revenue_sma_7"] = df["revenue"].rolling(window=7).mean()

# Rolling with min_periods
df["revenue_sma_7"] = df["revenue"].rolling(window=7, min_periods=1).mean()

# Multiple rolling stats
df["revenue_rolling_std"] = df["revenue"].rolling(7).std()
df["revenue_rolling_max"] = df["revenue"].rolling(7).max()
```
]

=== Expanding Windows

#codeblock[
```python
# Cumulative (expanding) statistics
df["cumulative_revenue"] = df["revenue"].expanding().sum()
df["cumulative_avg"] = df["revenue"].expanding().mean()
df["cumulative_max"] = df["revenue"].expanding().max()
```
]

=== Exponential Weighted

#codeblock[
```python
# EWMA (exponentially weighted moving average)
df["revenue_ewm"] = df["revenue"].ewm(span=7, adjust=False).mean()
```
]

== Performance Considerations

#codeblock[
```python
# Use observed=True for high-cardinality categorical groups
result = df.groupby("category", observed=True)["revenue"].sum()

# Use sort=False if order doesn't matter
result = df.groupby("category", sort=False)["revenue"].sum()

# Convert group keys to categorical first
df["category"] = df["category"].astype("category")
```
]

== Summary

| Operation | Method |
|---|---|
| Group and aggregate | #ic("df.groupby(...).agg(...)") |
| Named aggregations | #ic("df.groupby(...).agg(name=(col, func))") |
| Broadcast group stats | #ic("df.groupby(...).transform(...)") |
| Filter groups | #ic("df.groupby(...).filter(...)") |
| Pivot table | #ic("pd.pivot_table(...)") |
| Cross-tabulation | #ic("pd.crosstab(...)") |
| Binning | #ic("pd.cut()"), #ic("pd.qcut()") |
| Rolling windows | #ic("df.rolling(...)") |
| Expanding windows | #ic("df.expanding(...)") |

== Exercises

1. Load the Titanic dataset (#ic("seaborn.load_dataset('titanic')")) and compute survival rate by passenger class and gender.
2. Use named aggregation to compute total fare, average age, and survival count by embarkation port.
3. Add a column showing the percentage of total fare contributed by each passenger within their class.
4. Create a pivot table showing average fare by class and embarkation port, with margins.
5. Use #ic("pd.cut()") to bin ages into groups and compute survival rates per age group.
6. Compute the 7-day rolling average of a time-series and plot both the original and smoothed series.
