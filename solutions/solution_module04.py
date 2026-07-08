"""
Module 4 Solution: Introduction to Pandas
------------------------------------------
Complete solution with all 5 tasks.
"""

import numpy as np
import pandas as pd

# ===========================================================================
# TASK 1: Create Series from Various Data
# ===========================================================================
print("=" * 60)
print("TASK 1: Create Series from Various Data")
print("=" * 60)

# 1. From a list
s1 = pd.Series([10, 20, 30, 40, 50])
print("1. Series from list:")
print(s1)
print()

# 2. From a dictionary
s2 = pd.Series({'a': 100, 'b': 200, 'c': 300})
print("2. Series from dictionary:")
print(s2)
print()

# 3. From a NumPy array with custom index
s3 = pd.Series(np.array([1.5, 2.5, 3.5, 4.5]), index=['x', 'y', 'z', 'w'])
print("3. Series from NumPy array with custom index:")
print(s3)
print()

# 4. From a scalar value repeated
s4 = pd.Series(42, index=range(5), name='constant')
print("4. Series from scalar repeated:")
print(s4)
print()


# ===========================================================================
# TASK 2: Create a DataFrame with Real Data
# ===========================================================================
print("=" * 60)
print("TASK 2: Create a DataFrame with Real Data")
print("=" * 60)

data = {
    'country': ['Brazil', 'Egypt', 'India', 'Germany', 'Australia'],
    'capital': ['Brasília', 'Cairo', 'New Delhi', 'Berlin', 'Canberra'],
    'population_million': [213.0, 104.0, 1380.0, 83.0, 25.7],
    'area_km2': [8515767, 1002450, 3287263, 357114, 7692024],
    'gdp_billion': [1444.7, 398.4, 3176.3, 3846.0, 1392.5]
}

df = pd.DataFrame(data)

print("DataFrame:")
print(df)
print()
print(f"Shape: {df.shape}")
print()
print("Column names and dtypes:")
print(df.dtypes)
print()
print("Summary statistics:")
print(df.describe())
print()


# ===========================================================================
# TASK 3: Select / Subset Data
# ===========================================================================
print("=" * 60)
print("TASK 3: Select / Subset Data")
print("=" * 60)

# 1. Select single column as Series
country_series = df['country']
print("1. Single column as Series:")
print(country_series)
print()

# 2. Select multiple columns as DataFrame
subset = df[['country', 'gdp_billion']]
print("2. Multiple columns as DataFrame:")
print(subset)
print()

# 3. Select third row with iloc
row_3 = df.iloc[2]
print("3. Third row using iloc:")
print(row_3)
print()

# 4. Boolean selection with loc
filtered = df.loc[df['population_million'] > 100, ['country', 'population_million']]
print("4. Boolean selection with loc:")
print(filtered)
print()

# 5. Single cell with at
capital_india = df.at[2, 'capital']
print(f"5. Capital of India (using at): {capital_india}")
print()


# ===========================================================================
# TASK 4: Filter Data with Conditions
# ===========================================================================
print("=" * 60)
print("TASK 4: Filter Data with Conditions")
print("=" * 60)

# 1. GDP > 1000
gdp_1000 = df[df['gdp_billion'] > 1000][['country', 'gdp_billion']]
print("1. Countries with GDP > 1000 billion:")
print(gdp_1000)
print()

# 2. 50 <= population <= 500
pop_range = df[df['population_million'].between(50, 500)][['country', 'population_million']]
print("2. Countries with population between 50 and 500 million:")
print(pop_range)
print()

# 3. NOT in Asia
not_asia = df[df['country'] != 'India'][['country']]
print("3. Countries NOT in Asia:")
print(not_asia)
print()

# 4. area > 1,000,000 OR GDP < 500
area_or_gdp = df[(df['area_km2'] > 1_000_000) | (df['gdp_billion'] < 500)][['country', 'area_km2', 'gdp_billion']]
print("4. Area > 1M km2 OR GDP < 500B:")
print(area_or_gdp)
print()

# 5. Using query: population density > 0.01
df['density'] = df['population_million'] * 1e6 / df['area_km2']
dense = df.query('density > 0.01')[['country']]
df.drop(columns='density', inplace=True)
print("5. Countries with density > 0.01 people/km2:")
print(dense)
print()


# ===========================================================================
# TASK 5: Sort and Rank Data
# ===========================================================================
print("=" * 60)
print("TASK 5: Sort and Rank Data")
print("=" * 60)

# 1. Sort GDP descending
gdp_desc = df.sort_values('gdp_billion', ascending=False)[['country', 'gdp_billion']]
print("1. Sorted by GDP descending:")
print(gdp_desc)
print()

# 2. Sort by population ascending, area descending
pop_area = df.sort_values(['population_million', 'area_km2'], ascending=[True, False])[['country', 'population_million', 'area_km2']]
print("2. Sorted by population ascending, area descending:")
print(pop_area)
print()

# 3. Rank by population density
df['density'] = df['population_million'] * 1e6 / df['area_km2']
df['density_rank'] = df['density'].rank(method='average', ascending=True)
print("3. Density rank (1 = lowest density):")
print(df[['country', 'density', 'density_rank']].to_string(index=False))
print()

# 4. Rank GDP with dense method
df['gdp_rank'] = df['gdp_billion'].rank(method='dense', ascending=True)
print("4. GDP rank (dense method):")
print(df[['country', 'gdp_billion', 'gdp_rank']].to_string(index=False))
print()

# 5. Sort by gdp_rank
gdp_rank_sorted = df.sort_values('gdp_rank')[['country', 'gdp_billion', 'gdp_rank']]
print("5. Sorted by gdp_rank:")
print(gdp_rank_sorted.to_string(index=False))
print()

# Cleanup
df.drop(columns=['density', 'density_rank', 'gdp_rank'], inplace=True)

print("All tasks completed successfully.")
