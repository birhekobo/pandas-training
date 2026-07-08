// ============================================================
// Chapter 10 — Merging, Joining, and Concatenating
// ============================================================

#import "../common.typ": *

= Merging, Joining, and Concatenating

Real-world data is rarely in a single table. This chapter covers how to combine data from multiple sources using pandas.

== Concatenation

#ic("pd.concat()") stacks DataFrames either vertically (rows) or horizontally (columns):

=== Row-wise (Appending)

#codeblock[
```python
import pandas as pd

df1 = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
df2 = pd.DataFrame({"A": [5, 6], "B": [7, 8]})
df3 = pd.DataFrame({"A": [9, 10], "B": [11, 12]})

# Stack rows
result = pd.concat([df1, df2, df3], ignore_index=True)
print(result)
#    A   B
# 0  1   3
# 1  2   4
# 2  5   7
# 3  6   8
# 4  9  11
# 5 10  12
```
]

=== Column-wise (Side-by-Side)

#codeblock[
```python
df_left = pd.DataFrame({"id": [1, 2], "name": ["Alice", "Bob"]})
df_right = pd.DataFrame({"id": [1, 2], "salary": [50000, 60000]})

# Match by index
result = pd.concat([df_left.set_index("id"), df_right.set_index("id")], axis=1)
print(result)
```
]

=== Handling Mismatched Columns

#codeblock[
```python
df1 = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
df2 = pd.DataFrame({"A": [5, 6], "C": [7, 8]})

# Union of columns (outer join) — default
print(pd.concat([df1, df2]))
#    A    B    C
# 0  1  3.0  NaN
# 1  2  4.0  NaN
# 2  5  NaN  7.0
# 3  6  NaN  8.0

# Intersection of columns (inner join)
print(pd.concat([df1, df2], join="inner"))
#    A
# 0  1
# 1  2
# 2  5
# 3  6
```
]

== The Merge Function

#ic("pd.merge()") provides SQL-style joins:

=== One-to-One Merge

#codeblock[
```python
left = pd.DataFrame({
    "id": [1, 2, 3],
    "name": ["Alice", "Bob", "Charlie"],
})
right = pd.DataFrame({
    "id": [1, 2, 4],
    "salary": [50000, 60000, 70000],
})

# Inner join — only matching keys
result = pd.merge(left, right, on="id", how="inner")
print(result)
#    id   name  salary
# 0   1  Alice   50000
# 1   2    Bob   60000

# Left join — keep all left rows
result = pd.merge(left, right, on="id", how="left")
print(result)
#    id     name  salary
# 0   1    Alice 50000.0
# 1   2      Bob 60000.0
# 2   3  Charlie      NaN

# Right join
result = pd.merge(left, right, on="id", how="right")

# Outer join — all keys from both
result = pd.merge(left, right, on="id", how="outer")
```
]

#note[The #ic("how") parameter controls the join type. Use "inner" when you want only matching records, "left" to preserve the left table, "right" for the right table, and "outer" for all records from both.]

=== Merging on Different Column Names

#codeblock[
```python
left = pd.DataFrame({"id": [1, 2], "name": ["Alice", "Bob"]})
right = pd.DataFrame({"emp_id": [1, 2], "salary": [50000, 60000]})

result = pd.merge(left, right, left_on="id", right_on="emp_id")
print(result)
```
]

=== Merging on Index

#codeblock[
```python
left = pd.DataFrame({"name": ["Alice", "Bob"]}, index=[1, 2])
right = pd.DataFrame({"salary": [50000, 60000]}, index=[1, 2])

result = pd.merge(left, right, left_index=True, right_index=True)
print(result)
```
]

== One-to-Many and Many-to-Many

#codeblock[
```python
# One-to-many: one customer → many orders
customers = pd.DataFrame({
    "customer_id": [1, 2],
    "name": ["Alice", "Bob"],
})
orders = pd.DataFrame({
    "order_id": [101, 102, 103],
    "customer_id": [1, 1, 2],
    "amount": [100, 200, 300],
})

result = pd.merge(customers, orders, on="customer_id", how="left")
print(result)
#    customer_id   name  order_id  amount
# 0           1  Alice       101     100
# 1           1  Alice       102     200
# 2           2    Bob       103     300
```
]

=== Handling Duplicate Keys

#codeblock[
```python
# Many-to-many merge — produces a Cartesian product
left = pd.DataFrame({"key": ["a", "a"], "value_l": [1, 2]})
right = pd.DataFrame({"key": ["a", "a"], "value_r": [10, 20]})

result = pd.merge(left, right, on="key")
print(result)
#   key  value_l  value_r
# 0   a        1       10
# 1   a        1       20
# 2   a        2       10
# 3   a        2       20
```
]

== The .join() Method

#ic(".join()") is a convenient shorthand when joining on the index:

#codeblock[
```python
left = pd.DataFrame({"name": ["Alice", "Bob"]}, index=[1, 2])
right = pd.DataFrame({"salary": [50000, 60000]}, index=[1, 2])

result = left.join(right)
print(result)
```
]

== Avoiding Common Merge Pitfalls

#warning[Always check for duplicate keys before merging. Duplicate keys can silently multiply your row count and introduce subtle bugs.]

#codeblock[
```python
# Check for duplicate keys before merging
print(left["key"].duplicated().sum())
print(right["key"].duplicated().sum())

# Validate merge result
before = len(left)
result = pd.merge(left, right, on="key", how="left")
after = len(result)
if after != before:
    print(f"WARNING: Row count changed from {before} to {after}")

# Use validate parameter to enforce merge types
result = pd.merge(
    left, right, on="key",
    validate="one_to_one",  # raises error if not one-to-one
)
```
]

== Indices and Merging

=== Setting the Index

#codeblock[
```python
# Set index before merging
df1 = df1.set_index("id")
df2 = df2.set_index("id")
result = df1.join(df2)
```
]

=== Reset Index After Merge

#codeblock[
```python
result = pd.merge(left, right, on="id").reset_index(drop=True)
```
]

== Combining DataFrames with Overlapping Data

#ic("df.combine_first()") fills NaN values in the first DataFrame with values from the second:

#codeblock[
```python
df1 = pd.DataFrame({"A": [1, np.nan, 3], "B": [4, 5, np.nan]})
df2 = pd.DataFrame({"A": [10, 20, 30], "B": [40, 50, 60]})

result = df1.combine_first(df2)
print(result)
#      A     B
# 0   1.0   4.0
# 1  20.0   5.0
# 2   3.0  60.0
```
]

== Real-World Merge Example

#codeblock[
```python
customers = pd.read_csv("customers.csv")
orders = pd.read_csv("orders.csv")
products = pd.read_csv("products.csv")

# Pipeline
result = (
    orders
    .merge(customers[["customer_id", "name", "region"]], on="customer_id", how="left")
    .merge(products[["product_id", "product_name", "category"]], on="product_id", how="left")
    .assign(revenue=lambda x: x["price"] * x["quantity"])
    .groupby(["region", "category"])["revenue"]
    .sum()
    .reset_index()
)
print(result)
```
]

== Summary

| Operation | Function | Use case |
|---|---|---|
| Concatenate rows | #ic("pd.concat([...])") | Stack similar tables |
| Concatenate columns | #ic("pd.concat([...], axis=1)") | Side-by-side tables |
| SQL-style merge | #ic("pd.merge(left, right, ...)") | Join by key column |
| Index join | #ic("left.join(right)") | Join by index |
| Fill gaps | #ic("df1.combine_first(df2)") | Overlap/update |

== Exercises

1. Create two DataFrames — one for customers and one for orders — and perform a left merge to add customer details to each order.
2. Identify and handle duplicate keys in both tables before merging.
3. Use #ic("pd.concat()") to combine monthly sales files (each with identical columns) into a single DataFrame.
4. Create a many-to-many merge scenario and verify the Cartesian product behaviour.
5. Build a pipeline that merges three or more tables (e.g., customers → orders → products → reviews).
