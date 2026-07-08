# Module 10 Quiz: Merge and Join

**Instructions:** Choose the best answer for each question.

---

**1. Which function is used to combine DataFrames by columns?**
- A) `pd.merge()`
- B) `pd.concat()`
- C) `pd.join()`
- D) `pd.combine()`

**Answer:** A

---

**2. What type of join returns only rows with matching keys in both DataFrames?**
- A) Left join
- B) Right join
- C) Inner join
- D) Outer join

**Answer:** C

---

**3. Which join keeps all rows from the left DataFrame and matching rows from the right?**
- A) Left join
- B) Right join
- C) Inner join
- D) Outer join

**Answer:** A

---

**4. How do you merge on multiple keys?**
- A) `pd.merge(df1, df2, on=['key1', 'key2'])`
- B) `pd.merge(df1, df2, on='key1')`
- C) `pd.merge(df1, df2, left_on='key1', right_on='key2')`
- D) `pd.concat([df1, df2], axis=1)`

**Answer:** A

---

**5. What is the default join type in `pd.merge()`?**
- A) Left
- B) Right
- C) Inner
- D) Outer

**Answer:** C

---

**6. Which method joins DataFrames based on their index?**
- A) `.join()`
- B) `.merge()`
- C) `.concat()`
- D) `.combine()`

**Answer:** A

---

**7. How do you concatenate DataFrames vertically?**
- A) `pd.concat([df1, df2], axis=0)`
- B) `pd.concat([df1, df2], axis=1)`
- C) `pd.merge(df1, df2)`
- D) `df1.append(df2)`

**Answer:** A

---

**8. What does `how='outer'` do in a merge?**
- A) Keeps only matching rows
- B) Keeps all rows from both DataFrames
- C) Keeps all rows from the left DataFrame
- D) Keeps all rows from the right DataFrame

**Answer:** B

---

**9. Which parameter specifies the columns to join on when they have different names?**
- A) `on`
- B) `left_on` and `right_on`
- C) `left_key` and `right_key`
- D) `join_on`

**Answer:** B

---

**10. What is the result of merging two DataFrames with no common key using a cross join?**
- A) Cartesian product of all rows
- B) Error
- C) Empty DataFrame
- D) Only matching rows

**Answer:** A
