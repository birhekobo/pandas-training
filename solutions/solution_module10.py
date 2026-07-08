"""
Module 10 Solution: Merge and Join
-----------------------------------
Complete solution demonstrating merge, join, concat, and set operations.
"""

from typing import List
import pandas as pd
import numpy as np

print("=" * 60)
print("TASK 1: Create Sample DataFrames")
print("=" * 60)

customers: pd.DataFrame = pd.DataFrame({
    'customer_id': [1, 2, 3, 4, 5],
    'name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
    'city': ['New York', 'London', 'Paris', 'Tokyo', 'Sydney'],
    'age': [32, 45, 28, 38, 51]
})
print(f"Customers:\n{customers}")

orders: pd.DataFrame = pd.DataFrame({
    'order_id': [101, 102, 103, 104, 105],
    'customer_id': [1, 2, 2, 4, 6],
    'amount': [250, 180, 320, 410, 95],
    'order_date': pd.to_datetime(['2024-01-15', '2024-02-20', '2024-03-10',
                                   '2024-04-05', '2024-05-12'])
})
print(f"\nOrders:\n{orders}")

print("\n" + "=" * 60)
print("TASK 2: Inner Merge")
print("=" * 60)

inner: pd.DataFrame = pd.merge(customers, orders, on='customer_id', how='inner')
print(f"Inner merge ({len(inner)} rows):\n{inner}")

print("\n" + "=" * 60)
print("TASK 3: Left Merge")
print("=" * 60)

left: pd.DataFrame = pd.merge(customers, orders, on='customer_id', how='left')
print(f"Left merge ({len(left)} rows):\n{left}")

print("\n" + "=" * 60)
print("TASK 4: Right Merge")
print("=" * 60)

right: pd.DataFrame = pd.merge(customers, orders, on='customer_id', how='right')
print(f"Right merge ({len(right)} rows):\n{right}")

print("\n" + "=" * 60)
print("TASK 5: Outer Merge")
print("=" * 60)

outer: pd.DataFrame = pd.merge(customers, orders, on='customer_id', how='outer')
print(f"Outer merge ({len(outer)} rows):\n{outer}")

print("\n" + "=" * 60)
print("TASK 6: Merge on Multiple Keys")
print("=" * 60)

left_multi: pd.DataFrame = pd.DataFrame({
    'key1': ['A', 'B', 'C'],
    'key2': ['X', 'Y', 'Z'],
    'value_left': [1, 2, 3]
})
right_multi: pd.DataFrame = pd.DataFrame({
    'key1': ['A', 'B', 'D'],
    'key2': ['X', 'Y', 'W'],
    'value_right': [10, 20, 30]
})
multi: pd.DataFrame = pd.merge(left_multi, right_multi, on=['key1', 'key2'], how='inner')
print(f"Multi-key merge:\n{multi}")

print("\n" + "=" * 60)
print("TASK 7: Index Join")
print("=" * 60)

left_idx: pd.DataFrame = pd.DataFrame({'A': [1, 2, 3]}, index=['a', 'b', 'c'])
right_idx: pd.DataFrame = pd.DataFrame({'B': [4, 5, 6]}, index=['b', 'c', 'd'])
join_inner: pd.DataFrame = left_idx.join(right_idx, how='inner')
join_outer: pd.DataFrame = left_idx.join(right_idx, how='outer')
print(f"Inner join:\n{join_inner}")
print(f"\nOuter join:\n{join_outer}")

print("\n" + "=" * 60)
print("TASK 8: Concat Operations")
print("=" * 60)

df1: pd.DataFrame = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
df2: pd.DataFrame = pd.DataFrame({'A': [5, 6], 'B': [7, 8]})
concat_rows: pd.DataFrame = pd.concat([df1, df2], axis=0, ignore_index=True)
print(f"Row concat:\n{concat_rows}")

df3: pd.DataFrame = pd.DataFrame({'C': [9, 10], 'D': [11, 12]})
concat_cols: pd.DataFrame = pd.concat([df1, df3], axis=1)
print(f"\nColumn concat:\n{concat_cols}")

print("\n" + "=" * 60)
print("TASK 9: Set Operations on Indexes")
print("=" * 60)

idx1: pd.Index = pd.Index([1, 2, 3, 4, 5])
idx2: pd.Index = pd.Index([4, 5, 6, 7, 8])
print(f"Union: {idx1.union(idx2).tolist()}")
print(f"Intersection: {idx1.intersection(idx2).tolist()}")
print(f"Difference (1 - 2): {idx1.difference(idx2).tolist()}")

print("\nAll merge and join tasks completed successfully.")
