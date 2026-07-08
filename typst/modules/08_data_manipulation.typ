// ============================================================
// Chapter 8 — Data Manipulation
// ============================================================

#import "../common.typ": *

= Data Manipulation

Data manipulation — transforming, filtering, sorting, and deriving new columns — is where pandas truly shines. This chapter covers the essential operations you will use daily.

== Column Operations

=== Selecting Columns

#codeblock[
```python
import pandas as pd

df = pd.read_csv("sales.csv")

# Single column (Series)
df["price"]
df.price     # attribute style — not recommended for production

# Multiple columns (DataFrame)
df[["product", "price", "quantity"]]

# Columns matching a pattern
df.filter(like="price")         # columns containing "price"
df.filter(regex="^rev")          # columns starting with "rev"
df.filter(items=["a", "b"])     # exact list
```
]

=== Adding and Modifying Columns

#codeblock[
```python
# Simple assignment
df["revenue"] = df["price"] * df["quantity"]
df["discounted_price"] = df["price"] * 0.9

# Conditional columns with numpy.where
import numpy as np
df["price_tier"] = np.where(df["price"] >= 50, "high", "low")

# Multiple conditions with np.select
conditions = [
    df["price"] < 20,
    df["price"] < 50,
    df["price"] < 80,
]
choices = ["budget", "mid", "premium"]
df["tier"] = np.select(conditions, choices, default="luxury")

# Using .assign() — fluent style
df = df.assign(
    revenue=lambda x: x["price"] * x["quantity"],
    margin=lambda x: x["revenue"] * 0.3,
    profit=lambda x: x["revenue"] - x["margin"],
)
```
]

== The .assign() Method

#ic(".assign()") allows chaining and is preferred over in-place modification:

#codeblock[
```python
df = (
    df
    .assign(revenue=lambda x: x["price"] * x["quantity"])
    .assign(margin=lambda x: x["revenue"] * 0.3)
    .assign(
        profit=lambda x: x["revenue"] - x["margin"],
        high_value=lambda x: x["revenue"] > 100,
    )
)
```
]

#tip[Using lambda functions inside #ic(".assign()") ensures each column is computed using the current state of the DataFrame. This allows you to chain computation without worrying about column order.]

== Filtering Rows

#codeblock[
```python
# Boolean indexing
df[df["price"] > 50]
df[(df["price"] > 50) & (df["category"] == "Electronics")]
df[(df["price"] < 10) | (df["price"] > 90)]

# Using .query() — cleaner syntax
df.query("price > 50")
df.query("price > 50 and category == 'Electronics'")
df.query("price < 10 or price > 90")
df.query("revenue > revenue.mean()")  # reference other columns

# Using .isin()
df[df["category"].isin(["Electronics", "Books"])]

# Using .between()
df[df["price"].between(20, 50)]

# Using .str methods
df[df["product"].str.contains("laptop", case=False, na=False)]

# Filter by index
df[df.index.isin([0, 1, 2])]
```
]

== Sorting

#codeblock[
```python
# Sort by single column
df_sorted = df.sort_values("price")
df_sorted = df.sort_values("price", ascending=False)

# Sort by multiple columns
df_sorted = df.sort_values(["category", "price"], ascending=[True, False])

# Sort by index
df_sorted = df.sort_index()

# Reset index after sorting
df_sorted = df.sort_values("price").reset_index(drop=True)
```
]

== Applying Functions

=== .apply()

#codeblock[
```python
# Apply to a column (element-wise)
df["price_category"] = df["price"].apply(
    lambda x: "cheap" if x < 30 else "expensive"
)

# Apply to multiple columns
df["description"] = df.apply(
    lambda row: f"{row['product']} — {row['category']}",
    axis=1,
)

# Apply with numpy functions
df["price_log"] = df["price"].apply(np.log1p)
```
]

#warning[#ic("df.apply(axis=1)") is convenient but slow for large DataFrames. Prefer vectorised operations or #ic("df.transform()") when possible.]

=== .map() and .replace()

#codeblock[
```python
# Map values in a column
df["category_code"] = df["category"].map({
    "Electronics": 1,
    "Books": 2,
    "Clothing": 3,
})

# Replace values
df["status"] = df["status"].replace({
    "y": True,
    "n": False,
    "Y": True,
    "N": False,
})
```
]

=== .transform()

#codeblock[
```python
# Transform — must return same-length array
df["price_normalized"] = df.groupby("category")["price"].transform(
    lambda x: (x - x.mean()) / x.std()
)

# z-score per group
df["price_zscore"] = df.groupby("category")["price"].transform(
    lambda x: (x - x.mean()) / x.std()
)
```
]

== Working with Index

#codeblock[
```python
# Set index
df = df.set_index("order_id")

# Reset index
df = df.reset_index()

# Sort by index
df = df.sort_index()

# Reindex — align to a new index
new_index = pd.RangeIndex(0, 100)
df = df.reindex(new_index)

# Set multi-index
df = df.set_index(["category", "product"])

# Swap levels
df = df.swaplevel()
df = df.sort_index(level=0)
```
]

== The pipe() Method

#ic(".pipe()") allows you to chain custom functions:

#codeblock[
```python
def add_revenue(df, price_col, qty_col):
    return df.assign(revenue=df[price_col] * df[qty_col])

def filter_high_value(df, threshold=100):
    return df[df["revenue"] > threshold]

def add_tier(df):
    return df.assign(tier=np.select(
        [df["revenue"] < 50, df["revenue"] < 200],
        ["low", "mid"],
        default="high",
    ))

result = (
    pd.read_csv("sales.csv")
    .pipe(add_revenue, "price", "quantity")
    .pipe(filter_high_value, threshold=50)
    .pipe(add_tier)
)
```
]

#tip[The #ic(".pipe()") method is the pandas equivalent of the UNIX pipe operator. It makes complex data pipelines readable and testable.]

== Reshaping Data

=== Melting (wide → long)

#codeblock[
```python
# Wide format
wide_df = pd.DataFrame({
    "city": ["NY", "LA"],
    "2024": [100, 200],
    "2025": [150, 250],
    "2026": [180, 300],
})

# Melt to long format
long_df = wide_df.melt(
    id_vars=["city"],
    var_name="year",
    value_name="sales",
)
print(long_df)
#   city  year  sales
# 0   NY  2024    100
# 1   LA  2024    200
# 2   NY  2025    150
# 3   LA  2025    250
# 4   NY  2026    180
# 5   LA  2026    300
```
]

=== Pivoting (long → wide)

#codeblock[
```python
pivot_df = long_df.pivot(
    index="city",
    columns="year",
    values="sales",
)
print(pivot_df)
# year  2024  2025  2026
# city
# LA     200   250   300
# NY     100   150   180
```
]

=== Stack / Unstack

#codeblock[
```python
# Stack — pivot columns into rows
stacked = df.stack()

# Unstack — pivot rows into columns
unstacked = df.unstack()
```
]

== Summary

| Operation | Function |
|---|---|
| Select columns | #ic("df['col']"), #ic("df[['a','b']]"), #ic("df.filter()") |
| Add columns | #ic("df['new'] = ..."), #ic("df.assign()") |
| Filter rows | #ic("df[condition]"), #ic("df.query()"), #ic("df.isin()") |
| Sort | #ic("df.sort_values()"), #ic("df.sort_index()") |
| Apply functions | #ic("df.apply()"), #ic("df.map()"), #ic("df.transform()") |
| Reshape | #ic("df.melt()"), #ic("df.pivot()"), #ic("df.stack()") |
| Chain operations | #ic("df.pipe()"), #ic("df.assign()"), #ic("df.query()") |

== Exercises

1. Load a dataset and add a column that categorises rows based on a numeric column using #ic("np.select()").
2. Filter rows using #ic("df.query()") with at least three conditions.
3. Write a multi-step pipeline using #ic("df.pipe()") that: reads data, cleans it, adds derived columns, and filters.
4. Reshape a wide DataFrame (e.g., years as columns) to long format using #ic("df.melt()"), then pivot it back.
5. Use #ic("df.transform()") to compute z-scores of a numeric column grouped by a categorical column.
