# Module 5 Assignment: Reading Data

**Objective:** Master loading data from various file formats using Pandas.

---

## Task 1: Read CSV

1. Load the sales data from `../datasets/sales/sales_data.csv` using `pd.read_csv()`.
2. Display the first 10 rows and the shape of the DataFrame.
3. Use `parse_dates` to parse the `date` column.
4. Set the `date` column as the index.

## Task 2: Handle CSV Options

1. Load a CSV with custom delimiter (tab-separated). Create a mock file for testing.
2. Load a CSV with missing values marked as "N/A" using the `na_values` parameter.
3. Load only specific columns using the `usecols` parameter.
4. Load the first 50 rows using the `nrows` parameter.

## Task 3: Read Excel

If you have an Excel file available:
1. Load a specific sheet using `sheet_name`.
2. Load multiple sheets into a dictionary of DataFrames.
3. Load an Excel file without a header row.

## Task 4: Read JSON and HTML

1. Load the sample JSON file from `../datasets/sample_vegetation_data.json`.
2. Display the loaded DataFrame and its data types.

## Submission Instructions

1. Save as `assignment_module05.py`.
2. Include comments explaining each loading method.
3. Submit to your course repository.
4. Deadline: As specified by your instructor.
