# Module 13 Quiz: Advanced Pandas

**Instructions:** Choose the best answer for each question.

---

**1. What is a MultiIndex in Pandas?**
- A) A hierarchical index with multiple levels
- B) A single-level index
- C) An index with mixed data types
- D) A duplicate index

**Answer:** A

---

**2. How do you create a MultiIndex DataFrame?**
- A) `pd.MultiIndex.from_tuples()`
- B) `df.set_index(['col1', 'col2'])`
- C) `pd.MultiIndex.from_frame()`
- D) All of the above

**Answer:** D

---

**3. What does `df.stack()` do?**
- A) Pivots columns into rows
- B) Pivots rows into columns
- C) Sorts the index
- D) Removes missing values

**Answer:** A

---

**4. What does `df.unstack()` do?**
- A) Pivots inner index levels into columns
- B) Pivots columns into rows
- C) Flattens the index
- D) Removes the index

**Answer:** A

---

**5. What does `pd.melt()` do?**
- A) Unpivots a DataFrame from wide to long format
- B) Pivots from long to wide format
- C) Melts data by applying a function
- D) Creates a pivot table

**Answer:** A

---

**6. Which method is used for vectorized string operations in Pandas?**
- A) `.str`
- B) `.string`
- C) `.text`
- D) `.char`

**Answer:** A

---

**7. How do you apply a custom function element-wise to a Series?**
- A) `.apply(func)`
- B) `.map(func)`
- C) `.transform(func)`
- D) Both A and B

**Answer:** D

---

**8. What does `pd.cut()` do?**
- A) Bins continuous data into discrete intervals
- B) Cuts rows from a DataFrame
- C) Cuts columns from a DataFrame
- D) Splits strings

**Answer:** A

---

**9. Which method converts a categorical variable into dummy/indicator variables?**
- A) `pd.get_dummies()`
- B) `pd.one_hot()`
- C) `pd.categorical()`
- D) `pd.dummy()`

**Answer:** A

---

**10. What is the purpose of `pd.merge_asof()`?**
- A) Merges DataFrames by nearest key values (for time series)
- B) Merges all rows as a Cartesian product
- C) Merges on index only
- D) Merges using SQL-like asof join

**Answer:** A
