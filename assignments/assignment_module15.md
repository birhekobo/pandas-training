# Module 15 Assignment: Comprehensive Exercises

**Objective:** Demonstrate mastery of all Pandas concepts through a set of comprehensive exercises.

---

## Instructions

Complete all exercises below. Each exercise builds on concepts from modules 1–14. Write clean, well-documented code with type hints.

---

## Exercise 1: Data Wrangling Pipeline

Using `../datasets/sales/sales_data.csv`:

1. Load the data and inspect: shape, dtypes, missing values, summary stats.
2. Handle missing values appropriately.
3. Remove duplicate rows.
4. Convert date strings to datetime and extract year, month, quarter.
5. Filter: only rows where `total_revenue > 100` and `region == 'North'`.
6. Sort by `date` descending, then `total_revenue` ascending.

## Exercise 2: Aggregation and Pivot

1. Group by `region` and compute: sum, mean, std of `total_revenue`.
2. Group by `category` and `region`, compute sum of `profit`.
3. Create a pivot table: rows = `region`, columns = `category`, values = `total_revenue`.
4. Create a crosstab of `region` vs `category` with margins.
5. Find which region-category combination has the highest average profit.

## Exercise 3: Merging and Joining

Assume you have two additional DataFrames:

```python
regions = pd.DataFrame({
    'region_code': ['N', 'S', 'E', 'W'],
    'region_name': ['North', 'South', 'East', 'West'],
    'manager': ['Alice', 'Bob', 'Charlie', 'Diana']
})
targets = pd.DataFrame({
    'region': ['North', 'South', 'East', 'West'],
    'target_revenue': [50000, 45000, 55000, 40000]
})
```

1. Merge the sales data with `targets` on `region`.
2. Calculate the difference between actual and target revenue.
3. Join `regions` to add manager information.
4. Which region exceeded its target by the most?

## Exercise 4: Time Series

1. Create a date range for 2024 at hourly frequency.
2. Generate random values and create a time series.
3. Resample to daily mean.
4. Compute a 7-day rolling average.
5. Detect anomalies: values more than 2 standard deviations from the rolling mean.

## Exercise 5: Visualization

Create and save the following:

1. Line plot: monthly revenue trend.
2. Bar chart: total revenue by region.
3. Box plot: profit distribution by category.
4. Heatmap: revenue by region and category.
5. Scatter plot: units vs. total_revenue with regression line.

---

## Submission Instructions

1. Save as `assignment_module15.py`.
2. Include all generated PNG files.
3. Submit to your course repository.
4. Deadline: As specified by your instructor.
