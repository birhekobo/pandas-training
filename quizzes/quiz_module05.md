# Module 05 Quiz: Reading Data

**Instructions:** Choose the best answer for each question.

---

**1. Which function is used to read a CSV file in Pandas?**
- A) `pd.read_csv()`
- B) `pd.load_csv()`
- C) `pd.import_csv()`
- D) `pd.open_csv()`

**Answer:** A

---

**2. How do you read only the first 100 rows of a CSV file?**
- A) `pd.read_csv('file.csv', nrows=100)`
- B) `pd.read_csv('file.csv', skiprows=100)`
- C) `pd.read_csv('file.csv', limit=100)`
- D) `pd.read_csv('file.csv', head=100)`

**Answer:** A

---

**3. Which parameter in `pd.read_csv()` is used to specify a custom delimiter?**
- A) `delim`
- B) `sep`
- C) `delimiter`
- D) Both B and C

**Answer:** D

---

**4. How do you handle missing values marked as "NA" or "null" when reading a CSV?**
- A) Set `na_values=['NA', 'null']`
- B) Use `fillna()` after reading
- C) Set `missing=['NA', 'null']`
- D) Pandas automatically detects all missing values

**Answer:** A

---

**5. Which function reads an Excel file?**
- A) `pd.read_excel()`
- B) `pd.read_xls()`
- C) `pd.read_excel_file()`
- D) `pd.import_excel()`

**Answer:** A

---

**6. How do you read a specific sheet from an Excel workbook?**
- A) `pd.read_excel('file.xlsx', sheet_name='Sheet1')`
- B) `pd.read_excel('file.xlsx', sheet='Sheet1')`
- C) `pd.read_excel('file.xlsx', sheetname='Sheet1')`
- D) `pd.read_excel('file.xlsx', index='Sheet1')`

**Answer:** A

---

**7. Which function reads data from a SQL database?**
- A) `pd.read_sql()`
- B) `pd.read_sql_query()`
- C) `pd.read_sql_table()`
- D) All of the above

**Answer:** D

---

**8. How do you read a JSON file into a DataFrame?**
- A) `pd.read_json()`
- B) `pd.load_json()`
- C) `pd.from_json()`
- D) `pd.json_to_df()`

**Answer:** A

---

**9. What does the `parse_dates` parameter do in `pd.read_csv()`?**
- A) Converts all columns to datetime
- B) Automatically parses specified columns as datetime objects
- C) Formats dates into strings
- D) Removes date columns

**Answer:** B

---

**10. How do you read a CSV file without a header row?**
- A) `pd.read_csv('file.csv', header=None)`
- B) `pd.read_csv('file.csv', no_header=True)`
- C) `pd.read_csv('file.csv', header=False)`
- D) `pd.read_csv('file.csv', skip_header=True)`

**Answer:** A
