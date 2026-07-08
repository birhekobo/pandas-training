// ============================================================
// Chapter 15 — Exercises
// ============================================================

#import "../common.typ": *

= Exercises

This chapter provides additional exercises organised by topic. Complete them to solidify your understanding of each area.

== Series and DataFrame Basics

1. Create a Series from a list of 20 random integers. Compute the sum, mean, median, min, max, and standard deviation.

2. Create a DataFrame with columns "name", "age", "city", "salary" and 10 rows. Use #ic(".loc") to select rows where salary > 50,000 and age < 35.

3. Add a new column "tax" that is 20% of the salary column.

4. Rename the "salary" column to "annual_salary". Then reorder columns so "name" is last.

5. Use #ic(".iloc") to select the last 5 rows and the first 2 columns.

6. Create a DataFrame with a DatetimeIndex and select all rows for a specific month.

== Data Cleaning

7. Load a CSV with missing values. Use different fill strategies for numeric vs categorical columns.

8. Detect and remove duplicate rows based on a subset of columns.

9. Write a function that detects outliers using the IQR method and replaces them with the median.

10. Normalise phone numbers to a consistent format: #ic("+1-XXX-XXX-XXXX").

11. Parse a column with mixed date formats (#ic("2026-01-15"), #ic("01/15/2026"), #ic("Jan 15, 2026")) into a single datetime column.

12. Clean a column of product prices that contains values like #ic("$1,234.56"), #ic(" 1234.56 "), and #ic("N/A").

== Grouping and Aggregation

13. Load the Titanic dataset from seaborn. Compute survival rate by sex and passenger class.

14. Find the average age of survivors vs non-survivors.

15. Create a pivot table showing the average fare paid by passengers in each class and embarkation port.

16. Use #ic("pd.cut()") to group ages into bins (0–12, 13–19, 20–35, 36–60, 60+) and compute survival rate per bin.

17. For each passenger class, find the passenger with the highest fare.

18. Compute the percentage of total fare contributed by each passenger within their class.

== Merging and Joining

19. Create two DataFrames — one for employees and one for departments — and perform all four types of joins (inner, left, right, outer). Document the differences in row counts.

20. Identify and resolve duplicate keys before merging.

21. Concatenate three DataFrames with the same columns but different rows. Verify the result has the expected shape.

22. Use #ic("df.combine_first()") to merge two DataFrames with overlapping but incomplete data.

23. Build a pipeline that merges customers → orders → products → reviews into a single analysis-ready DataFrame.

== Time Series

24. Generate a date range for the year 2026 with hourly frequency. Create a random walk series and plot it.

25. Load a time-series dataset, set the index, and resample to weekly frequency using three different aggregation functions.

26. Compute the 7-day and 30-day rolling mean of a series. Plot both on the same axes.

27. Calculate the year-over-year growth rate for each month.

28. Use #ic("shift()") to create a lag-1 and lag-7 version of a column. Compute the autocorrelation at each lag.

29. Implement a simple trading signal: buy when the 20-day SMA crosses above the 50-day SMA, sell when it crosses below.

== Visualization

30. Create a 2×2 subplot figure showing: a line chart of a time series, a histogram of a numeric column, a box plot grouped by category, and a scatter plot of two numeric columns.

31. Use seaborn to create a pair plot of four numeric columns coloured by a categorical column.

32. Customise a matplotlib figure with: title, axis labels, legend, grid, annotations, and a professional colour scheme.

33. Create a heatmap of a correlation matrix with annotated values.

34. Use #ic("df.style") to create a formatted table with conditional formatting and export to Excel.

== Advanced

35. Create a MultiIndex DataFrame with three levels. Practice slicing with #ic("pd.IndexSlice").

36. Downcast all numeric columns in a DataFrame and convert low-cardinality object columns to category. Measure memory savings.

37. Read a large CSV in chunks, apply a filter to each chunk, and combine the results.

38. Create a custom pandas accessor that adds a #ic("df.my.summarise()") method.

39. Use #ic("pd.eval()") and #ic("pd.query()") on a large DataFrame and compare execution time with standard operations.

40. Benchmark vectorised operations vs #ic(".apply()") vs a for-loop for a computation.

== Solutions

Solutions to all exercises are provided in the back matter. Try to solve each exercise yourself before looking at the solution.
