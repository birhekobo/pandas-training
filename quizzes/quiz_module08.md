# Module 08 Quiz: Data Manipulation

**Instructions:** Choose the best answer for each question.

---

**1. Which method adds a new column to a DataFrame?**
- A) `df['new'] = values`
- B) `df.add_column('new', values)`
- C) `df.insert_column('new', values)`
- D) `df.append_column('new', values)`

**Answer:** A

---

**2. How do you drop a column from a DataFrame?**
- A) `df.drop('col', axis=1)`
- B) `df.remove('col')`
- C) `df.delete('col')`
- D) `df.pop('col')`

**Answer:** A

---

**3. What does `df.rename(columns={'old': 'new'})` do?**
- A) Renames the index
- B) Renames a column
- C) Renames the DataFrame
- D) Creates a new column

**Answer:** B

---

**4. Which method applies a function to each element in a column?**
- A) `.apply()`
- B) `.map()`
- C) `.transform()`
- D) Both A and B

**Answer:** D

---

**5. How do you sort a DataFrame by a column in descending order?**
- A) `df.sort_values('col', ascending=False)`
- B) `df.sort('col', desc=True)`
- C) `df.order_by('col', descending=True)`
- D) `df.sort_values('col', reverse=True)`

**Answer:** A

---

**6. What does `df.reset_index()` do?**
- A) Resets the index to the default integer index
- B) Removes the index entirely
- C) Sorts the index
- D) Creates a new index from a column

**Answer:** A

---

**7. Which parameter in `pd.read_csv()` sets a column as the index?**
- A) `index`
- B) `index_col`
- C) `set_index`
- D) `row_index`

**Answer:** B

---

**8. How do you replace values in a column using a dictionary mapping?**
- A) `df['col'].map(mapping)`
- B) `df['col'].replace(mapping)`
- C) `df['col'].apply(mapping)`
- D) Both A and B

**Answer:** D

---

**9. What does `df.dropna(thresh=5)` do?**
- A) Drops rows with at least 5 missing values
- B) Drops rows with fewer than 5 non-NA values
- C) Keeps only the first 5 rows
- D) Drops columns with more than 5 missing values

**Answer:** B

---

**10. Which method is used to detect duplicated rows?**
- A) `.duplicated()`
- B) `.duplicates()`
- C) `.is_duplicate()`
- D) `.find_duplicates()`

**Answer:** A
