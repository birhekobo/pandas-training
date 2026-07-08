# Module 10 Assignment: Merge and Join

**Objective:** Master combining DataFrames using merge, join, and concatenation operations.

---

## Task 1: Merge Operations

Create two DataFrames and perform:

```python
import pandas as pd

customers = pd.DataFrame({
    'customer_id': [1, 2, 3, 4, 5],
    'name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
    'city': ['New York', 'London', 'Tokyo', 'Paris', 'Sydney']
})

orders = pd.DataFrame({
    'order_id': [101, 102, 103, 104, 105],
    'customer_id': [1, 2, 2, 5, 6],
    'product': ['Laptop', 'Phone', 'Tablet', 'Monitor', 'Keyboard'],
    'amount': [1200, 800, 450, 300, 100]
})
```

1. Inner merge on `customer_id`.
2. Left merge (keep all customers).
3. Right merge (keep all orders).
4. Outer merge (keep all records).

## Task 2: Join on Index

1. Set `customer_id` as index and use `.join()` with inner/outer options.
2. Compare results with merge operations.

## Task 3: Concatenation

1. Split the customers DataFrame into two and concatenate vertically.
2. Split the columns and concatenate horizontally.
3. Use `join='outer'` for mismatched columns.

## Task 4: Real-World Merge

1. Load the climate data from `../datasets/climate/climate_data.csv`.
2. Load the agriculture data from `../datasets/agriculture/agriculture_data.csv`.
3. Merge on common columns (region/year) using appropriate join type.
4. Analyze the merged result.

## Submission Instructions

1. Save as `assignment_module10.py`.
2. Print results with clear labels.
3. Submit to your course repository.
4. Deadline: As specified by your instructor.
