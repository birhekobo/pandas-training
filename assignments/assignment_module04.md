# Module 4 Assignment: Introduction to Pandas

**Objective**: Demonstrate proficiency with core Pandas data structures — Series and DataFrame — including creation, selection, filtering, sorting, and ranking.

---

## Task 1: Create Series from Various Data

Create four Pandas Series from the following sources:

1. **From a list**: `[10, 20, 30, 40, 50]` with default index.
2. **From a dictionary**: `{'a': 100, 'b': 200, 'c': 300}`.
3. **From a NumPy array**: `np.array([1.5, 2.5, 3.5, 4.5])` with index labels `['x', 'y', 'z', 'w']`.
4. **From a scalar**: value `42` repeated 5 times with index `range(5)` and name `"constant"`.

**Starter code**:
```python
import numpy as np
import pandas as pd

# 1. From list

# 2. From dictionary

# 3. From NumPy array with custom index

# 4. From scalar
```

**Expected output** (approximate):
```
1.
0    10
1    20
2    30
3    40
4    50
dtype: int64

2.
a    100
b    200
c    300
dtype: int64

3.
x    1.5
y    2.5
z    3.5
w    4.5
dtype: float64

4.
0    42
1    42
2    42
3    42
4    42
Name: constant, dtype: int64
```

---

## Task 2: Create a DataFrame with Real Data

Create a DataFrame containing information about **5 countries** with the following columns:
- `country` (string)
- `capital` (string)
- `population_million` (float)
- `area_km2` (int)
- `gdp_billion` (float)

Include at least one country from each continent. Print the DataFrame and also display its shape, column names, data types, and summary statistics for numeric columns.

**Starter code**:
```python
import pandas as pd

data = {
    'country': ['Brazil', 'Egypt', 'India', 'Germany', 'Australia'],
    'capital': ['Brasília', 'Cairo', 'New Delhi', 'Berlin', 'Canberra'],
    'population_million': [213.0, 104.0, 1380.0, 83.0, 25.7],
    'area_km2': [8515767, 1002450, 3287263, 357114, 7692024],
    'gdp_billion': [1444.7, 398.4, 3176.3, 3846.0, 1392.5]
}

df = pd.DataFrame(data)

# Print the DataFrame
# Print shape
# Print column names and dtypes
# Print summary statistics
```

**Expected output** (approximate):
```
     country    capital  population_million  area_km2  gdp_billion
0     Brazil   Brasília               213.0   8515767       1444.7
1      Egypt      Cairo               104.0   1002450        398.4
2      India  New Delhi              1380.0   3287263       3176.3
3    Germany     Berlin                83.0    357114       3846.0
4  Australia   Canberra                25.7   7692024       1392.5

Shape: (5, 5)
Columns: Index(['country', 'capital', 'population_million', 'area_km2', 'gdp_billion'], dtype='object')

       population_million       area_km2   gdp_billion
count           5.000000       5.000000      5.000000
mean          361.140000 4170741.400000   2051.580000
...                ...            ...           ...
```

---

## Task 3: Select / Subset Data

Using the DataFrame from Task 2:

1. Select the `country` column as a Series.
2. Select `country` and `gdp_billion` columns as a DataFrame.
3. Select the third row (index 2) using `.iloc[]`.
4. Select rows where `population_million > 100` using `.loc[]` — show only `country` and `population_million`.
5. Select a single cell value — the capital of India — using `.at[]`.

**Starter code**:
```python
# 1. Select single column as Series

# 2. Select multiple columns as DataFrame

# 3. Select third row with iloc

# 4. Boolean selection with loc

# 5. Single cell with at
```

**Expected output**:
```
1.
0        Brazil
1         Egypt
2         India
3       Germany
4     Australia
Name: country, dtype: object

2.
     country  gdp_billion
0     Brazil       1444.7
1      Egypt        398.4
2      India       3176.3
3    Germany       3846.0
4  Australia       1392.5

3.
country                India
capital           New Delhi
population_million     1380
area_km2            3287263
gdp_billion           3176.3
Name: 2, dtype: object

4.
  country  population_million
0  Brazil              213.0
1   Egypt              104.0
2   India             1380.0

5.
New Delhi
```

---

## Task 4: Filter Data with Conditions

Using the DataFrame from Task 2, perform the following filters:

1. Countries with GDP greater than 1000 billion.
2. Countries with population between 50 and 500 million (inclusive).
3. Countries that are NOT in Asia.
4. Countries with area > 1,000,000 km² **OR** GDP < 500 billion.
5. Use `.query()` to find countries where population density (population / area) > 0.01 people/km².

**Starter code**:
```python
# 1. GDP > 1000

# 2. 50 <= population <= 500

# 3. NOT in Asia (assume Asia = ['India'])

# 4. area > 1_000_000 OR GDP < 500

# 5. Using query
```

**Expected output**:
```
1.
     country  gdp_billion
0     Brazil       1444.7
2      India       3176.3
3    Germany       3846.0
4  Australia       1392.5

2.
     country  population_million
0     Brazil              213.0
1      Egypt              104.0
3    Germany               83.0
4  Australia               25.7

3.
     country
0     Brazil
1      Egypt
3    Germany
4  Australia

4.
     country  area_km2  gdp_billion
0     Brazil   8515767       1444.7
1      Egypt   1002450        398.4
2      India   3287263       3176.3
4  Australia   7692024       1392.5

5.
     country
0     Brazil
2      India
```

---

## Task 5: Sort and Rank Data

Using the DataFrame from Task 2:

1. Sort by `gdp_billion` in descending order.
2. Sort by `population_million` ascending, then by `area_km2` descending.
3. Add a column `density_rank` that ranks countries by population density (population / area), ascending (1 = lowest density).
4. Add a column `gdp_rank` that ranks countries by GDP using the "dense" method.
5. Sort by `gdp_rank` and display only `country`, `gdp_billion`, and `gdp_rank`.

**Starter code**:
```python
# 1. Sort GDP descending

# 2. Sort by population ascending, area descending

# 3. Rank by population density

# 4. Rank GDP with dense method

# 5. Sort by gdp_rank and display selected columns
```

**Expected output** (approximate):
```
1.
     country  gdp_billion
3    Germany       3846.0
2      India       3176.3
4  Australia       1392.5
0     Brazil       1444.7
1      Egypt        398.4

2.
     country  population_million  area_km2
4  Australia               25.7   7692024
3    Germany               83.0    357114
1      Egypt              104.0   1002450
0     Brazil              213.0   8515767
2      India             1380.0   3287263

3-5.
     country  gdp_billion  gdp_rank
1      Egypt        398.4         1
0     Brazil       1444.7         2
4  Australia       1392.5         2
2      India       3176.3         3
3    Germany       3846.0         4
```

---

## Submission Instructions

1. Save your completed script as `assignment_module04.py`.
2. Run the script and verify all outputs match the expected results.
3. Upload to your course repository under `assignments/`.
4. Ensure your code includes comments explaining each step.
5. Deadline: As specified by your instructor.
