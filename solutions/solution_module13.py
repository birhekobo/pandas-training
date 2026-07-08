"""
Module 13 Solution: Advanced Pandas
------------------------------------
MultiIndex, window functions, categorical data, and performance optimization.
"""

from typing import List, Dict, Any
import pandas as pd
import numpy as np
import time

np.random.seed(42)

print("=" * 60)
print("TASK 1: MultiIndex Operations")
print("=" * 60)

arrays: List[List[str]] = [
    ['North', 'North', 'South', 'South', 'East', 'East'],
    ['A', 'B', 'A', 'B', 'A', 'B']
]
index: pd.MultiIndex = pd.MultiIndex.from_arrays(arrays, names=['Region', 'Product'])
df_multi: pd.DataFrame = pd.DataFrame({
    'Sales': np.random.randint(100, 500, 6),
    'Quantity': np.random.randint(10, 100, 6),
}, index=index)
print("MultiIndex DataFrame:")
print(df_multi)

north_data: pd.DataFrame = df_multi.xs('North', level='Region')
print(f"\nCross-section 'North':\n{north_data}")

swapped: pd.DataFrame = df_multi.swaplevel().sort_index()
print(f"\nSwapped and sorted:\n{swapped}")

region_sum: pd.Series = df_multi.groupby(level='Region')['Sales'].sum()
print(f"\nSales by Region:\n{region_sum}")

print("\n" + "=" * 60)
print("TASK 2: Window Functions")
print("=" * 60)

s: pd.Series = pd.Series(np.random.randn(100).cumsum() + 100)
expanding_sum: pd.Series = s.expanding().sum()
ewm_mean: pd.Series = s.ewm(span=5, adjust=False).mean()
rolling_mean: pd.Series = s.rolling(window=10).mean()

print(f"Original (first 5): {s.head().values}")
print(f"Expanding sum (first 5): {expanding_sum.head().values}")
print(f"EWM mean (first 5): {ewm_mean.head().values}")
print(f"Rolling 10 mean (first 5): {rolling_mean.head().values}")

rank_dense: pd.Series = s.rank(method='dense')
rank_min: pd.Series = s.rank(method='min')
print(f"\nRank dense (first 5): {rank_dense.head().values}")
print(f"Rank min (first 5): {rank_min.head().values}")

print("\n" + "=" * 60)
print("TASK 3: Categorical Data")
print("=" * 60)

n: int = 10000
categories: List[str] = ['Low', 'Medium', 'High', 'Very High']
df_cat: pd.DataFrame = pd.DataFrame({
    'value': np.random.randn(n),
    'category_str': np.random.choice(categories, n)
})

str_memory: float = df_cat['category_str'].memory_usage(deep=True) / 1024
df_cat['category_cat'] = df_cat['category_str'].astype('category')
cat_memory: float = df_cat['category_cat'].memory_usage(deep=True) / 1024
print(f"String memory: {str_memory:.1f} KB")
print(f"Categorical memory: {cat_memory:.1f} KB")
print(f"Memory savings: {(1 - cat_memory / str_memory) * 100:.1f}%")

ordered_cats: pd.CategoricalDtype = pd.CategoricalDtype(
    categories=['Low', 'Medium', 'High', 'Very High'], ordered=True
)
df_cat['category_ordered'] = df_cat['category_str'].astype(ordered_cats)
print(f"\nWith ordered dtype:\n{df_cat['category_ordered'].value_counts().sort_index()}")

high_mask: pd.Series = df_cat['category_ordered'] >= 'High'
print(f"Values with category >= 'High': {high_mask.sum()}")

print("\n" + "=" * 60)
print("TASK 4: Performance Optimization")
print("=" * 60)

n_large: int = 100000
df_large: pd.DataFrame = pd.DataFrame({
    'A': np.random.randn(n_large),
    'B': np.random.randn(n_large),
    'C': np.random.choice(['X', 'Y', 'Z'], n_large)
})

start: float = time.time()
result_loop: List[float] = []
for i in range(len(df_large)):
    result_loop.append(df_large['A'].iloc[i] * df_large['B'].iloc[i] + df_large['A'].iloc[i])
loop_time: float = time.time() - start

start = time.time()
result_vec: np.ndarray = df_large['A'].values * df_large['B'].values + df_large['A'].values
vec_time: float = time.time() - start
print(f"Loop time: {loop_time:.4f}s")
print(f"Vectorized time: {vec_time:.4f}s")
print(f"Speedup: {loop_time / vec_time:.1f}x")

filter_query: pd.DataFrame = df_large.query('A > 0 and B < 0')
filter_bool: pd.DataFrame = df_large[(df_large['A'] > 0) & (df_large['B'] < 0)]
print(f"\nQuery result: {len(filter_query)} rows")
print(f"Boolean mask: {len(filter_bool)} rows")
print(f"Results match: {filter_query.equals(filter_bool)}")

df_large['C_encoded'], _ = pd.factorize(df_large['C'])
print(f"\nFactorized 'C': {df_large['C_encoded'].nunique()} unique values")

df_large['A_bin'] = pd.cut(df_large['A'], bins=5, labels=['VLow', 'Low', 'Mid', 'High', 'VHigh'])
print(f"\nCut bins:\n{df_large['A_bin'].value_counts().sort_index()}")

print("\nAll advanced pandas tasks completed successfully.")
