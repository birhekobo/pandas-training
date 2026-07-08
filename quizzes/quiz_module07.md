# Module 07 Quiz: Data Cleaning

**Instructions:** Choose the best answer for each question.

---

**1. Which method is used to remove rows with missing values from a DataFrame?**
- A) `.remove_na()`
- B) `.dropna()`
- C) `.delete_na()`
- D) `.clean_na()`

**Answer:** B

---

**2. How do you fill missing values with the median of a column?**
- A) `df.fillna(df.column.median())`
- B) `df['col'].fillna(df['col'].median())`
- C) `df['col'].replace(None, df['col'].median())`
- D) `df.fillna(method='median')`

**Answer:** B

---

**3. What does `method='ffill'` do in `fillna()`?**
- A) Fills forward — propagates the last valid value forward
- B) Fills backward — uses the next valid value
- C) Fills all values with the first value in the column
- D) Fills only NaN values with zero

**Answer:** A

---

**4. Which method is used to remove duplicate rows from a DataFrame?**
- A) `.deduplicate()`
- B) `.remove_duplicates()`
- C) `.drop_duplicates()`
- D) `.unique()`

**Answer:** C

---

**5. How do you convert a column of strings to numeric values in Pandas?**
- A) `df['col'].to_numeric()`
- B) `pd.to_numeric(df['col'])`
- C) `df['col'].astype('float')`
- D) Both B and C are valid

**Answer:** D

---

**6. What is the IQR method used for?**
- A) Handling missing values
- B) Detecting and removing outliers
- C) Converting data types
- D) Renaming columns

**Answer:** B

---

**7. Which method strips whitespace from string columns in Pandas?**
- A) `.strip()`
- B) `.str.strip()`
- C) `.clean()`
- D) `.trim()`

**Answer:** B

---

**8. How do you rename a column in a DataFrame?**
- A) `df.rename(columns={'old': 'new'})`
- B) `df.rename_column('old', 'new')`
- C) `df['new'] = df['old']`
- D) `df.set_name('old', 'new')`

**Answer:** A

---

**9. What does the `clip()` method do in Pandas?**
- A) Removes outliers outside a threshold
- B) Caps values to be within a specified lower and upper bound
- C) Clips columns by index
- D) Drops duplicate rows

**Answer:** B

---

**10. Which parameter in `pd.to_datetime()` handles invalid date strings without raising an error?**
- A) `errors='skip'`
- B) `errors='ignore'`
- C) `errors='coerce'`
- D) `errors='nan'`

**Answer:** C
