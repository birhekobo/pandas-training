# Module 09 Quiz: Aggregation

**Instructions:** Choose the best answer for each question.

---

**1. Which method is used to group data by one or more columns?**
- A) `.group()`
- B) `.groupby()`
- C) `.aggregate()`
- D) `.split()`

**Answer:** B

---

**2. What does `df.groupby('col')['values'].sum()` return?**
- A) A DataFrame
- B) A Series
- C) A list
- D) A dictionary

**Answer:** B

---

**3. How do you apply multiple aggregation functions to the same column?**
- A) `.agg(['sum', 'mean'])`
- B) `.aggregate(['sum', 'mean'])`
- C) `.apply(['sum', 'mean'])`
- D) Both A and B

**Answer:** D

---

**4. What is a pivot table used for?**
- A) Reshaping data with rows and columns based on group keys
- B) Sorting data
- C) Filtering rows
- D) Merging DataFrames

**Answer:** A

---

**5. Which function creates a cross-tabulation of two or more factors?**
- A) `pd.pivot_table()`
- B) `pd.crosstab()`
- C) `pd.cross_table()`
- D) `pd.groupby()`

**Answer:** B

---

**6. What does the `margins=True` parameter do in a pivot table?**
- A) Adds row and column totals
- B) Removes empty cells
- C) Sorts the table
- D) Rounds the values

**Answer:** A

---

**7. How do you unstack a multi-level index?**
- A) `.unstack()`
- B) `.stack()`
- C) `.pivot()`
- D) `.melt()`

**Answer:** A

---

**8. What does `pd.crosstab()` normalize='index' do?**
- A) Normalizes by column totals
- B) Normalizes by row totals (each row sums to 1)
- C) Normalizes by the total sum
- D) No normalization

**Answer:** B

---

**9. Which method is used to reset a grouped result into a flat DataFrame?**
- A) `.reset_index()`
- B) `.flatten()`
- C) `.ungroup()`
- D) `.pivot()`

**Answer:** A

---

**10. What is the purpose of named aggregation in Pandas?**
- A) To give custom names to aggregated columns
- B) To rename the index
- C) To create pivot tables
- D) To merge DataFrames

**Answer:** A
