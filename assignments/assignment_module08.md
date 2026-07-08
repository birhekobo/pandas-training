# Module 8 Assignment: Data Manipulation

**Objective:** Apply data manipulation techniques including column operations, filtering, sorting, and applying functions.

---

## Task 1: Column Operations

Using the sales data from `../datasets/sales/sales_data.csv`:
1. Add a new column `profit_margin` = `profit / total_revenue * 100`.
2. Rename columns to use snake_case (e.g., `total_revenue` to `total_revenue`).
3. Drop the `discount_pct` column.
4. Reorder columns so that `date` is first.

## Task 2: Filtering

1. Filter rows where `total_revenue > 1000` and `region == 'North'`.
2. Filter rows where `category` is `'Electronics'` or `'Clothing'`.
3. Use `.query()` to find rows with profit margin > 10%.
4. Use `.between()` to filter rows where `units` between 5 and 20.

## Task 3: Sorting and Ranking

1. Sort by `total_revenue` descending.
2. Sort by `region` ascending and `profit` descending.
3. Add a rank column for `total_revenue` (dense method).
4. Add a rank column for `profit` within each `region`.

## Task 4: Apply Functions

1. Use `.apply()` to convert `region` to uppercase.
2. Use `.map()` to map `region` abbreviations (N, S, E, W) to full names.
3. Use `.applymap()` to format all monetary values with a dollar sign.

## Submission Instructions

1. Save as `assignment_module08.py`.
2. Print results after each operation.
3. Submit to your course repository.
4. Deadline: As specified by your instructor.
