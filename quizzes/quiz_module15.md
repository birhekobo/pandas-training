# Module 15 Quiz: Exercises Review

**Instructions:** Choose the best answer for each question.

---

**1. Which method is used to select a subset of rows from a DataFrame?**
- A) `.loc[]`
- B) `.iloc[]`
- C) Boolean indexing
- D) All of the above

**Answer:** D

---

**2. How do you calculate the mean of each numeric column in a DataFrame?**
- A) `.mean()`
- B) `.average()`
- C) `.avg()`
- D) `.summarize()`

**Answer:** A

---

**3. What is the difference between `loc` and `iloc`?**
- A) `loc` uses labels, `iloc` uses integer positions
- B) `loc` uses integer positions, `iloc` uses labels
- C) They are interchangeable
- D) `loc` works only on rows

**Answer:** A

---

**4. Which method combines DataFrames by adding rows?**
- A) `pd.concat([df1, df2], axis=0)`
- B) `pd.concat([df1, df2], axis=1)`
- C) `pd.merge(df1, df2)`
- D) `df1.join(df2)`

**Answer:** A

---

**5. How do you create a new column based on an existing column?**
- A) `df['new'] = df['old'] * 2`
- B) `df.insert('new', df['old'] * 2)`
- C) `df['new'] = df['old'].apply(lambda x: x * 2)`
- D) All of the above

**Answer:** D

---

**6. What does `df.groupby('col').size()` return?**
- A) The number of rows in each group
- B) The sum of each group
- C) The mean of each group
- D) A list of group names

**Answer:** A

---

**7. How do you fill missing values with the column mean?**
- A) `df['col'].fillna(df['col'].mean())`
- B) `df['col'].fillna(df.mean())`
- C) `df['col'].replace(None, df['col'].mean())`
- D) `df['col'].interpolate()`

**Answer:** A

---

**8. Which plot is best for showing the frequency distribution of a categorical variable?**
- A) Bar chart
- B) Scatter plot
- C) Line chart
- D) Histogram

**Answer:** A

---

**9. How do you sort a DataFrame by index?**
- A) `df.sort_index()`
- B) `df.sort_values()`
- C) `df.order()`
- D) `df.rank()`

**Answer:** A

---

**10. What does `df['col'].value_counts(normalize=True)` return?**
- A) Frequencies as proportions
- B) Absolute counts
- C) Sorted values
- D) Unique values

**Answer:** A
