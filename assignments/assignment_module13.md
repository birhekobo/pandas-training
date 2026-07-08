# Module 13 Assignment: Advanced Pandas

**Objective:** Master advanced Pandas features including MultiIndex, window functions, categorical data, and performance optimization.

---

## Task 1: MultiIndex Operations

Using sales data from `../datasets/sales/sales_data.csv`:

1. Create a MultiIndex DataFrame with `region` and `category` as index levels.
2. Use `.xs()` to extract data for a specific region.
3. Use `.swaplevel()` and `.sort_index()` to reorder levels.
4. Group by a specific level of the MultiIndex.
5. Use `.loc[]` with tuples to select specific rows.

## Task 2: Window Functions

1. Create a DataFrame with 100 random values and compute an expanding sum.
2. Compute an exponentially weighted moving average (EWM) with `span=5`.
3. Compare simple moving average vs. EWM on a synthetic time series.
4. Use `.rank()` with `method='dense'` and `method='min'`.

## Task 3: Categorical Data

1. Convert a string column to `category` dtype.
2. Add a new category with `.cat.add_categories()`.
3. Remove unused categories with `.cat.remove_unused_categories()`.
4. Reorder categories with `.cat.reorder_categories()`.
5. Demonstrate memory savings of categorical vs. object dtype.

## Task 4: Performance Optimization

1. Use `pd.eval()` for efficient boolean filtering.
2. Use `df.query()` for readable filtering.
3. Benchmark a vectorized operation vs. a loop.
4. Use `pd.factorize()` to encode string columns.
5. Use `pd.cut()` and `pd.qcut()` for binning.

## Submission Instructions

1. Save as `assignment_module13.py`.
2. Include all code and output comments.
3. Submit to your course repository.
4. Deadline: As specified by your instructor.
