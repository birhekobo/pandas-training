# Module 9 Assignment: Aggregation with Pandas

**Objective**: Master data aggregation using `groupby`, `pivot_table`, `crosstab`, and visualization of aggregated results.

---

## Dataset: `sales_data.csv`

Load the sales dataset from the course materials. It contains the following columns:

| Column | Description | Example |
|--------|-------------|---------|
| `date` | Date of sale | `2024-01-15` |
| `region` | Sales region | `North`, `South`, `East`, `West` |
| `city` | City name | `Mumbai`, `Chicago`, `Berlin` |
| `category` | Product category | `Electronics`, `Clothing`, `Food` |
| `product` | Product name | `Laptop`, `T-shirt`, `Rice` |
| `units` | Units sold | `15` |
| `unit_price` | Price per unit | `45000.0` |
| `total_revenue` | `units * unit_price` | `675000.0` |
| `discount_pct` | Discount applied (%) | `10.0` |
| `profit` | Profit after costs | `101250.0` |

---

## Tasks

### Task 1: Load and Explore

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('../datasets/sales/sales_data.csv', parse_dates=['date'])
```

- Display the first and last 5 rows.
- Show basic info and summary statistics.
- Add columns: `year`, `month`, `quarter` extracted from `date`.

---

### Task 2: GroupBy — Single and Multiple Categories

1. **Total revenue by region** — group by `region`, sum `total_revenue`. Sort descending.
2. **Total profit by category** — group by `category`, sum `profit`.
3. **Multiple groupby**: group by `[region, category]`, calculate:
   - Total units sold
   - Average unit price
   - Total revenue
   - Mean discount percentage
4. Find the **top 3 most profitable products** across all regions.

**Starter code:**
```python
# 1. Revenue by region

# 2. Profit by category

# 3. Multi-level groupby with agg

# 4. Top 3 products by profit
```

---

### Task 3: Multiple Aggregations per Group

Use `.agg()` to compute multiple statistics per group:

1. Group by `region` and compute for `total_revenue`:
   - `sum`, `mean`, `std`, `min`, `max`, `count`
2. Group by `category` and compute:
   - `units`: `sum`, `mean`
   - `profit`: `sum`, `mean`
   - `discount_pct`: `mean`, `max`
3. Use **named aggregation** (Pandas 0.25+) for clear column naming.

```python
# 1. Region aggregations
df.groupby('region')['total_revenue'].agg(...)

# 2. Category with multiple columns

# 3. Named aggregation
```

---

### Task 4: Pivot Table

Create pivot tables from the sales data:

1. **Pivot**: `region` as rows, `category` as columns, `total_revenue` as values (sum).
2. **Pivot with margins**: Same as above, but add row and column totals (`margins=True`).
3. **Multi-level pivot**: `region` rows, `category` columns, show both `total_revenue` (sum) and `units` (mean) as values.
4. **Heatmap visualization**: Plot the pivot table from (1) as a heatmap using `plt.imshow` or `seaborn.heatmap`.

```python
# 1. Basic pivot
pd.pivot_table(df, index='region', columns='category', values='total_revenue', aggfunc='sum')

# 2. With margins

# 3. Multi-value pivot

# 4. Heatmap
import seaborn as sns
sns.heatmap(pivot, annot=True, fmt='.0f', cmap='YlOrRd')
plt.title('Total Revenue by Region and Category')
plt.tight_layout()
plt.savefig('pivot_heatmap.png')
plt.show()
```

---

### Task 5: Cross-Tabulation

Use `pd.crosstab()` for frequency analysis:

1. **Region vs Category** — count of transactions.
2. **Region vs Category** — normalized by row (index) to show percentages.
3. **Region vs Quarter** — sum of `total_revenue`.
4. **Region vs Category** with **margins** and **normalize='all'**.

```python
# 1. Frequency crosstab
pd.crosstab(df['region'], df['category'])

# 2. Row-normalized

# 3. Revenue crosstab by quarter

# 4. With margins and normalize
```

---

### Task 6: Visualize Aggregated Results

Create at least **three** visualizations:

1. **Bar chart**: Total revenue by region (from Task 2.1) — use `plt.bar` or `df.plot(kind='bar')`.
2. **Stacked bar chart**: Revenue by region and category (from Task 4.1).
3. **Pie chart**: Profit share by category.
4. **Bonus**: Line chart of monthly revenue trend.

```python
# 1. Bar chart
revenue_by_region.plot(kind='bar', title='Total Revenue by Region')
plt.ylabel('Total Revenue')
plt.tight_layout()
plt.savefig('revenue_by_region.png')

# 2. Stacked bar
pivot.plot(kind='bar', stacked=True, title='Revenue by Region and Category')

# 3. Pie chart
profit_by_category.plot(kind='pie', autopct='%1.1f%%', title='Profit Share by Category')
```

---

## Submission Guidelines

1. Submit a single Python script `assignment_module09.py`.
2. All charts should be saved as PNG files and submitted alongside the script.
3. Ensure all pivot tables and groupby results are printed to the console.
4. Use appropriate formatting — display floats with 2 decimal places where relevant.
5. Include comments explaining each aggregation operation.
6. Deadline: As specified by your instructor.
