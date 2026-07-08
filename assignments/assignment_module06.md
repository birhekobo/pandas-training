# Module 6 Assignment: Data Inspection

**Objective:** Develop skills to inspect, summarize, and understand DataFrames.

---

## Task 1: Basic Inspection

Using the sales data from `../datasets/sales/sales_data.csv`:
1. Display the first and last 5 rows.
2. Show the shape, column names, and data types.
3. Use `.info()` to get a concise summary.
4. Use `.describe()` for numeric column statistics.

## Task 2: Missing Value Analysis

1. Count missing values in each column using `.isnull().sum()`.
2. Calculate the percentage of missing values per column.
3. Visualize missing values using a bar chart.

## Task 3: Value Analysis

1. Get unique values and their counts for the `region` column.
2. Use `.value_counts()` on `category` and `region` columns.
3. Create a cross-tabulation of `region` vs `category`.
4. Count unique values using `.nunique()` for each column.

## Task 4: Statistical Summaries

1. Calculate mean, median, min, max, and standard deviation for numeric columns.
2. Use `.quantile()` to find the 25th, 50th, and 75th percentiles.
3. Calculate correlation matrix using `.corr()`.
4. Find the skewness and kurtosis of numeric columns.

## Submission Instructions

1. Save as `assignment_module06.py`.
2. Print all results with clear labels.
3. Submit to your course repository.
4. Deadline: As specified by your instructor.
