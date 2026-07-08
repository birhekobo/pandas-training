# Module 04 Quiz: Introduction to Pandas - Series and DataFrame

**Instructions:** Choose the best answer for each question.

---

**1. What is a Pandas Series?**
- A) A two-dimensional labeled data structure
- B) A one-dimensional labeled array capable of holding any data type
- C) A three-dimensional data panel
- D) An unlabeled array of homogeneous data

**Answer:** B

---

**2. Which of the following creates a Pandas Series from a list `[1, 2, 3]`?**
- A) `pd.Series([1, 2, 3])`
- B) `pd.DataFrame([1, 2, 3])`
- C) `pd.array([1, 2, 3])`
- D) `Series([1, 2, 3])`

**Answer:** A

---

**3. How do you access the index labels of a Series?**
- A) `.values`
- B) `.labels`
- C) `.index`
- D) `.keys`

**Answer:** C

---

**4. What does `df.loc[0]` return on a DataFrame with default integer index?**
- A) The first column
- B) The first row as a Series
- C) The value at position [0, 0]
- D) An error

**Answer:** B

---

**5. What is the difference between `loc` and `iloc`?**
- A) There is no difference
- B) `loc` uses label-based indexing; `iloc` uses integer position-based indexing
- C) `loc` works only on columns; `iloc` works only on rows
- D) `loc` returns a copy; `iloc` returns a view

**Answer:** B

---

**6. Which method is used to filter rows based on a condition in a DataFrame?**
- A) `.select()`
- B) `.filter()`
- C) Boolean indexing with `df[condition]`
- D) `.where()` only

**Answer:** C

---

**7. How do you check the number of rows and columns in a DataFrame?**
- A) `.size`
- B) `.length`
- C) `.shape`
- D) `.dim`

**Answer:** C

---

**8. Which of the following sorts a DataFrame by values in column 'Age' in descending order?**
- A) `df.sort_values('Age')`
- B) `df.sort_values(by='Age', ascending=False)`
- C) `df.sort('Age', reverse=True)`
- D) `df.order_by('Age', desc=True)`

**Answer:** B

---

**9. How do you select a single column from a DataFrame as a Series?**
- A) `df[['Age']]`
- B) `df['Age']`
- C) `df.get('Age')`
- D) `df.column('Age')`

**Answer:** B

---

**10. What does `df.describe()` do?**
- A) Prints the first 5 rows of the DataFrame
- B) Prints the column names and data types
- C) Generates descriptive statistics for numeric columns
- D) Deletes missing values from the DataFrame

**Answer:** C
