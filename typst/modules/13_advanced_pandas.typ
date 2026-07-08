// ============================================================
// Chapter 13 — Advanced Pandas
// ============================================================

#import "../common.typ": *

= Advanced Pandas

This chapter covers advanced pandas features that will take your data manipulation skills to the next level: performance optimisation, working with large datasets, multi-index operations, custom extensions, and more.

== MultiIndex (Hierarchical Indexing)

MultiIndex allows you to work with data that has more than one key per row.

=== Creating MultiIndex

#codeblock[
```python
import pandas as pd
import numpy as np

# From list of tuples
index = pd.MultiIndex.from_tuples(
    [("A", 1), ("A", 2), ("B", 1), ("B", 2)],
    names=["group", "subgroup"],
)
df = pd.DataFrame({"value": [10, 20, 30, 40]}, index=index)
print(df)

# From product of iterables
index = pd.MultiIndex.from_product(
    [["A", "B", "C"], [1, 2, 3]],
    names=["group", "sub"],
)
df = pd.DataFrame(np.random.randn(9, 2), index=index, columns=["x", "y"])
print(df)
```
]

=== Indexing with MultiIndex

#codeblock[
```python
# Select outer level
print(df.loc["A"])

# Select inner level
print(df.loc[("A", 1)])

# Slice across levels
print(df.loc["A":"B"])

# Cross-section
print(df.xs(key=1, level="sub"))

# Using pd.IndexSlice for complex slicing
idx = pd.IndexSlice
print(df.loc[idx["A":"B", 1:2], :])
```
]

=== MultiIndex Operations

#codeblock[
```python
# Unstack — move inner level to columns
print(df.unstack())

# Stack — move columns to inner index level
print(df.stack())

# Swap levels
print(df.swaplevel())

# Sort by specific level
print(df.sort_index(level="group"))

# Aggregate across levels
print(df.groupby(level="group").sum())
print(df.groupby(level=["group", "sub"]).mean())
```
]

== Working with Large Datasets

=== Chunking

#codeblock[
```python
# Read in chunks to handle files larger than memory
chunk_size = 100_000
results = []

for chunk in pd.read_csv("massive_file.csv", chunksize=chunk_size):
    # Process each chunk
    chunk = chunk[chunk["category"] == "Electronics"]
    results.append(chunk)

df = pd.concat(results, ignore_index=True)
```
]

=== Efficient Data Types

#codeblock[
```python
# Downcast numeric types
df["int_col"] = pd.to_numeric(df["int_col"], downcast="unsigned")
df["float_col"] = pd.to_numeric(df["float_col"], downcast="float")

# Use categorical for low-cardinality strings
df["category"] = df["category"].astype("category")

# Use sparse data types for mostly-zero columns
df["zero_heavy"] = pd.arrays.SparseArray(df["zero_heavy"].values)

# Memory comparison
print(df.memory_usage(deep=True) / 1024**2, "MB")
```
]

=== Using Dask for Out-of-Core Computation

#codeblock[
```python
# pip install dask
import dask.dataframe as dd

# Read as Dask DataFrame (lazy, partitioned)
ddf = dd.read_csv("massive_file.csv", blocksize="100MB")

# Computations are lazy — trigger with .compute()
result = ddf.groupby("category")["revenue"].sum().compute()
print(result)
```
]

=== Reading Only What You Need

#codeblock[
```python
# Specify columns to read
df = pd.read_csv("wide_file.csv", usecols=["id", "name", "revenue"])

# Type inference with low_memory=False for mixed columns
df = pd.read_csv("large.csv", low_memory=False)
```
]

== Working with Strings

Pandas provides vectorised string methods via #ic(".str"):

#codeblock[
```python
# Pattern matching
df["email_valid"] = df["email"].str.contains(r"@.*\\\\.", na=False, regex=True)

# Extraction
df["domain"] = df["email"].str.extract(r"@(.+)")

# Split
df[["first", "last"]] = df["name"].str.split(" ", n=1, expand=True)

# String length
df["name_length"] = df["name"].str.len()

# Padding
df["id_padded"] = df["id"].astype(str).str.zfill(6)

# Replace
df["clean_phone"] = df["phone"].str.replace(r"[^0-9]", "", regex=True)
```
]

== Working with Categories

#codeblock[
```python
# Create categorical
df["category"] = df["category"].astype("category")

# Add categories (even if not present in data)
df["category"] = df["category"].cat.add_categories(["NewCategory"])

# Remove unused categories
df["category"] = df["category"].cat.remove_unused_categories()

# Reorder categories (affects sorting and plotting)
df["category"] = df["category"].cat.reorder_categories(
    ["low", "medium", "high"], ordered=True
)

# Rename categories
df["category"] = df["category"].cat.rename_categories({"old": "new"})
```
]

== Styler API

The #ic("Styler") API allows you to format and highlight DataFrames for display:

#codeblock[
```python
# Conditional formatting
df.style.highlight_max(color="lightgreen")
df.style.highlight_null(color="red")

# Color gradient
df.style.background_gradient(cmap="Blues")

# Bar charts in cells
df.style.bar(subset=["revenue"], color="#1a5276")

# Custom formatting
df.style.format({
    "revenue": "${:,.2f}",
    "price": "${:.2f}",
    "pct": "{:.1%}",
})

# Chain all together
styled = (
    df.style
    .format({"revenue": "${:,.2f}"})
    .background_gradient(subset=["revenue"], cmap="Blues")
    .bar(subset=["quantity"], color="#27ae60")
    .highlight_max(subset=["revenue"], color="lightgreen")
)

# Export to Excel with styling
styled.to_excel("styled_output.xlsx", engine="openpyxl")
```
]

== Custom Extensions

=== Custom Accessors

Create your own #ic(".str")-like accessor:

#codeblock[
```python
@pd.api.extensions.register_dataframe_accessor("eda")
class EDAAccessor:
    def __init__(self, pandas_obj):
        self._obj = pandas_obj

    def missing_summary(self):
        return self._obj.isna().sum().to_frame("missing")

    def memory_report(self):
        return self._obj.memory_usage(deep=True).to_frame("bytes")

    def correlation_highlights(self, threshold=0.8):
        corr = self._obj.select_dtypes(include="number").corr()
        return corr[abs(corr) > threshold].stack().dropna()

# Usage
df.eda.missing_summary()
df.eda.memory_report()
```
]

=== Extension Types

Custom extension types for specialised data:

#codeblock[
```python
from pandas.api.extensions import ExtensionArray, register_extension_dtype

# Register custom dtype (example: currency with precision)
@register_extension_dtype
class CurrencyDtype:
    pass
```
]

== Performance Optimisation

=== Use Vectorised Operations

#codeblock[
```python
# SLOW — loop
for i in range(len(df)):
    df.loc[i, "new_col"] = df.loc[i, "a"] * 2

# FAST — vectorised
df["new_col"] = df["a"] * 2

# SLOW — apply
df["new_col"] = df.apply(lambda r: r["a"] * r["b"], axis=1)

# FAST — vectorised
df["new_col"] = df["a"] * df["b"]
```
]

#tip[Vectorised operations are 10-100× faster than loops and 2-5× faster than #ic("apply"). Always prefer vectorised code when possible.]

=== Use .loc for Assignment

#codeblock[
```python
# Use .loc for setting values in a subset
# SLOW (chained assignment):
df[df["a"] > 0]["b"] = 1

# FAST:
df.loc[df["a"] > 0, "b"] = 1
```
]

=== Use inplace=False (Fluent API)

#codeblock[
```python
# SLOW — repeated inplace mutations
df.dropna(inplace=True)
df.sort_values("a", inplace=True)
df.reset_index(drop=True, inplace=True)

# FAST — fluent chaining
df = df.dropna().sort_values("a").reset_index(drop=True)
```
]

=== Use eval() and query() for Large DataFrames

#codeblock[
```python
# eval — fast expression evaluation
df["revenue"] = df.eval("price * quantity")

# query — fast filtering
result = df.query("category == 'Electronics' and price > 50")
```
]

=== Use NumPy for Raw Computations

#codeblock[
```python
# For pure numeric operations, extract values
values = df[["a", "b", "c"]].values  # NumPy array
result = values @ np.linalg.inv(values.T @ values) @ values.T
```
]

=== Parallelisation

#codeblock[
```python
# Using swifter (pip install swifter)
import swifter

# Automatically decides whether to vectorise or parallelise
df["new"] = df["text"].swifter.apply(complex_function)

# Using pandarallel (pip install pandarallel)
from pandarallel import pandarallel
pandarallel.initialize(progress_bar=True)
df["new"] = df["text"].parallel_apply(complex_function)
```
]

== Summary

- *MultiIndex* enables hierarchical indexing and complex reshaping
- *Large datasets*: use chunking, downcasting, categorical dtypes, and Dask
- *String methods*: #ic(".str") provides vectorised string operations
- *Categories*: memory-efficient with ordering support
- *Styler API*: format and highlight DataFrames for presentation
- *Custom accessors*: extend pandas with your own domain-specific methods
- *Performance*: prefer vectorised, use #ic(".loc"), chain operations, avoid loops

== Exercises

1. Create a MultiIndex DataFrame with three levels. Practice slicing with #ic("pd.IndexSlice").
2. Compare memory usage of a DataFrame with default types vs optimised types (downcast + categorical).
3. Use chunking to read a large file (generate a synthetic 1M-row CSV) and compute the mean of a column.
4. Create a custom accessor that adds three utility methods to any DataFrame.
5. Use the Styler API to create a formatted report and export to Excel.
6. Benchmark vectorised operations vs #ic("apply") vs loops for a column transformation.
