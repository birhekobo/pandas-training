// ============================================================
// Chapter 4 — Introduction to Series and DataFrame
// ============================================================

#import "../common.typ": *

= Introduction to Series and DataFrame

This chapter introduces the two core pandas data structures — #ic("Series") and #ic("DataFrame") — and shows how to create, inspect, and manipulate them.

== The Series

A #ic("Series") is a one-dimensional labelled array. Think of it as a column in a spreadsheet or a dictionary with ordered keys.

=== Creating a Series

#codeblock[
```python
import pandas as pd
import numpy as np

# From a list
s1 = pd.Series([10, 20, 30, 40])
print(s1)

# From a NumPy array
s2 = pd.Series(np.random.randn(5))

# From a dictionary (keys become index)
s3 = pd.Series({"a": 1, "b": 2, "c": 3})

# With explicit index
s4 = pd.Series([100, 200, 300], index=["x", "y", "z"])
```
]

Output:
#codeblock[
```python
0    10
1    20
2    30
3    40
dtype: int64

a    1
b    2
c    3
dtype: int64
```
]

=== Series Attributes

#codeblock[
```python
s = pd.Series([1, 2, 3, 4], index=["a", "b", "c", "d"])

print(s.values)       # array([1, 2, 3, 4])
print(s.index)        # Index(['a', 'b', 'c', 'd'], dtype='object')
print(s.dtype)        # int64
print(s.shape)        # (4,)
print(s.size)         # 4
print(s.name)         # None (can set: s.name = "scores")
```
]

=== Indexing a Series

#codeblock[
```python
print(s["a"])          # 1 — by label
print(s[0])           # 1 — by position
print(s["a":"c"])     # slicing by label (inclusive of end)
print(s[0:2])         # slicing by position (exclusive of end)

# Boolean indexing
print(s[s > 2])       # c    3, d    4

# Fancy indexing
print(s[["a", "c"]])  # a    1, c    3
```
]

=== Series Operations

Series support vectorised operations (like NumPy):

#codeblock[
```python
a = pd.Series([1, 2, 3])
b = pd.Series([4, 5, 6])

print(a + b)          # 5, 7, 9
print(a * 10)         # 10, 20, 30
print(a.mean())       # 2.0
print(a.std())        # 1.0
print(a.apply(lambda x: x**2))  # 1, 4, 9
```
]

=== Alignment

Series align by index during operations. Missing labels become #ic("NaN"):

#codeblock[
```python
s1 = pd.Series([1, 2, 3], index=["a", "b", "c"])
s2 = pd.Series([4, 5, 6], index=["b", "c", "d"])
print(s1 + s2)
# a    NaN
# b    6.0
# c    8.0
# d    NaN
# dtype: float64
```
]

== The DataFrame

A DataFrame is a two-dimensional labelled data structure. Think of it as a spreadsheet, a SQL table, or a dictionary of Series objects.

=== Creating a DataFrame

#codeblock[
```python
# From a dictionary of lists
df1 = pd.DataFrame({
    "name": ["Alice", "Bob", "Charlie"],
    "age": [25, 30, 35],
    "salary": [50000, 60000, 70000],
})

# From a list of dictionaries
df2 = pd.DataFrame([
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 30},
])

# From a NumPy array
df3 = pd.DataFrame(
    np.random.randn(4, 3),
    columns=["A", "B", "C"],
    index=pd.date_range("2026-01-01", periods=4),
)

# From a CSV file
df4 = pd.read_csv("data.csv")
```
]

=== DataFrame Attributes

#codeblock[
```python
print(df.columns)      # Index(['name', 'age', 'salary'], dtype='object')
print(df.index)        # RangeIndex(start=0, stop=3, step=1)
print(df.values)       # NumPy array (3×3)
print(df.shape)        # (3, 3)
print(df.dtypes)       # column data types
print(df.info())       # concise summary
```
]

=== Accessing Columns

#codeblock[
```python
# Single column → Series
print(df["name"])
print(df.name)            # attribute-style (caution: conflicts)

# Multiple columns → DataFrame
print(df[["name", "salary"]])

# Add a new column
df["bonus"] = df["salary"] * 0.1

# Delete a column
del df["bonus"]
```
]

=== Accessing Rows

#codeblock[
```python
# .loc — label-based indexing
print(df.loc[0])          # first row by label
print(df.loc[0:2])        # rows 0 through 2 (inclusive)
print(df.loc[[0, 2]])     # rows 0 and 2

# .iloc — position-based indexing
print(df.iloc[0])         # first row by position
print(df.iloc[0:2])       # rows 0, 1 (exclusive)
print(df.iloc[:, 0])      # first column (all rows)

# .at / .iat — fast single-value access
print(df.at[0, "name"])   # label-based
print(df.iat[0, 0])       # position-based
```
]

=== Boolean Indexing (Filtering)

#codeblock[
```python
# Filter rows
older = df[df["age"] > 30]
print(older)

# Multiple conditions
result = df[(df["age"] > 25) & (df["salary"] > 55000)]

# Using .query() — cleaner syntax
result = df.query("age > 25 and salary > 55000")
```
]

#tip[Use #ic("df.query()") for complex filters — it is often faster and easier to read than boolean indexing with & and |.]

=== Copying vs Viewing

#warning[Be careful with chained assignment. Pandas may return a view or a copy, and the behaviour is not always predictable. Use #ic(".copy()") when you intend to modify a subset:]

#codeblock[
```python
# Will likely trigger a SettingWithCopyWarning:
df[df["age"] > 30]["bonus"] = 5000

# Correct approach:
mask = df["age"] > 30
df.loc[mask, "bonus"] = 5000

# Or copy explicitly:
subset = df[df["age"] > 30].copy()
subset["bonus"] = 5000
```
]

== Data Types and Conversion

#codeblock[
```python
print(df.dtypes)

# Convert types
df["age"] = df["age"].astype(float)
df["date"] = pd.to_datetime(df["date"])
df["category"] = df["category"].astype("category")
```
]

== Renaming and Reordering

#codeblock[
```python
# Rename columns
df.rename(columns={"name": "full_name", "age": "years"}, inplace=True)

# Reorder columns
df = df[["salary", "name", "age"]]

# Reset index
df.reset_index(drop=True, inplace=True)
```
]

#note[The #ic("inplace=True") parameter modifies the DataFrame in place rather than returning a new one. Many pandas veterans avoid it because it makes chaining harder. Prefer the fluent style: #ic("df = df.rename(...)").]

== Summary

- #ic("Series") is a 1D labelled array; #ic("DataFrame") is a 2D labelled table.
- Use #ic(".loc") for label-based indexing, #ic(".iloc") for position-based.
- Boolean indexing with #ic("df[condition]") filters rows.
- Always use #ic(".copy()") to avoid #ic("SettingWithCopyWarning").
- Pandas aligns data automatically by index.

== Exercises

1. Create a Series from a list of 10 random integers between 1 and 100. Compute the mean, median, and standard deviation.
2. Create a DataFrame with 5 columns and 10 rows of random data. Name the columns "A" through "E".
3. Using your DataFrame, select rows where column "A" > 0.5 using both boolean indexing and #ic(".query()").
4. Add a new column "F" that is the sum of columns "A" through "E".
5. Use #ic(".loc") and #ic(".iloc") to select the last 3 rows and the first 2 columns.
6. Create a DataFrame with some missing index labels and observe alignment behaviour.
