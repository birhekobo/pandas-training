"""
Module 6 Solution: Data Inspection
-----------------------------------
Comprehensive data inspection: info, describe, value_counts, unique, etc.
"""

from typing import List, Optional
import pandas as pd
import numpy as np

import os

print("=" * 60)
print("TASK 1: Load and Basic Inspection")
print("=" * 60)

sales_path: str = os.path.join('..', 'datasets', 'sales', 'sales_data.csv')
df: pd.DataFrame = pd.read_csv(sales_path, parse_dates=['date'])

print(f"Shape: {df.shape}")
print(f"\nColumn names:\n{list(df.columns)}")
print(f"\nData types:\n{df.dtypes}")

print("\n" + "=" * 60)
print("TASK 2: Head, Tail, and Sample")
print("=" * 60)

print(f"First 5 rows:\n{df.head()}")
print(f"\nLast 5 rows:\n{df.tail()}")
print(f"\nRandom sample (3 rows):\n{df.sample(3)}")

print("\n" + "=" * 60)
print("TASK 3: Info and Memory Usage")
print("=" * 60)

print(f"Info:")
df.info()
print(f"\nMemory usage: {df.memory_usage(deep=True).sum() / 1024:.2f} KB")

print("\n" + "=" * 60)
print("TASK 4: Summary Statistics")
print("=" * 60)

print(f"Describe numeric:\n{df.describe()}")
print(f"\nDescribe all:\n{df.describe(include='all')}")
print(f"\nDescribe object columns:\n{df.describe(include='object')}")

print("\n" + "=" * 60)
print("TASK 5: Value Counts and Unique")
print("=" * 60)

categorical_cols: List[str] = ['region', 'category', 'product']
for col in categorical_cols:
    if col in df.columns:
        print(f"\n'{col}' value counts:\n{df[col].value_counts()}")
        print(f"Unique count: {df[col].nunique()}")

print("\n" + "=" * 60)
print("TASK 6: Missing Value Analysis")
print("=" * 60)

print(f"Missing values:\n{df.isnull().sum()}")
print(f"\nMissing percentage:\n{(df.isnull().mean() * 100).round(2)}")

print("\n" + "=" * 60)
print("TASK 7: Data Distribution Analysis")
print("=" * 60)

numeric_cols: List[str] = df.select_dtypes(include=[np.number]).columns.tolist()
if 'date' in numeric_cols:
    numeric_cols.remove('date')

for col in numeric_cols[:5]:
    print(f"\n'{col}': min={df[col].min():.2f}, max={df[col].max():.2f}, "
          f"mean={df[col].mean():.2f}, median={df[col].median():.2f}, "
          f"std={df[col].std():.2f}")
    q1: float = df[col].quantile(0.25)
    q3: float = df[col].quantile(0.75)
    print(f"  Q1={q1:.2f}, Q3={q3:.2f}, IQR={q3 - q1:.2f}")

print("\nAll data inspection tasks completed successfully.")
