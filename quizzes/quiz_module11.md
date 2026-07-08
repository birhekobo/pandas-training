# Module 11 Quiz: Time Series

**Instructions:** Choose the best answer for each question.

---

**1. Which function converts a column to datetime in Pandas?**
- A) `pd.to_datetime()`
- B) `pd.datetime()`
- C) `pd.parse_date()`
- D) `pd.as_datetime()`

**Answer:** A

---

**2. How do you set a datetime column as the index of a DataFrame?**
- A) `df.set_index('date')`
- B) `df.index = df['date']`
- C) `df.set_index(df['date'])`
- D) All of the above

**Answer:** D

---

**3. What does `df.resample('M').mean()` do?**
- A) Groups by month and calculates the mean
- B) Groups by minute and calculates the mean
- C) Resamples to monthly frequency and calculates the mean
- D) Resamples to minute frequency

**Answer:** C

---

**4. Which method calculates rolling statistics?**
- A) `.rolling()`
- B) `.moving()`
- C) `.window()`
- D) `.slide()`

**Answer:** A

---

**5. What does `df.shift(1)` do?**
- A) Shifts all data forward by 1 row
- B) Shifts the index by 1
- C) Calculates the difference from the previous row
- D) Moves the column by 1 position

**Answer:** A

---

**6. How do you calculate the percentage change between consecutive rows?**
- A) `.pct_change()`
- B) `.diff()`
- C) `.shift()`
- D) `.percent_change()`

**Answer:** A

---

**7. What is the purpose of `seasonal_decompose` from statsmodels?**
- A) To decompose a time series into trend, seasonal, and residual components
- B) To remove outliers from time series
- C) To forecast future values
- D) To calculate moving averages

**Answer:** A

---

**8. Which parameter in `pd.date_range()` specifies the number of periods?**
- A) `periods`
- B) `length`
- C) `count`
- D) `steps`

**Answer:** A

---

**9. What does `df.index.year` return?**
- A) The year component of a datetime index
- B) The total number of years
- C) A Boolean mask for the current year
- D) A list of unique years

**Answer:** A

---

**10. Which resample rule is used for year-end frequency?**
- A) `'Y'`
- B) `'YE'`
- C) `'A'`
- D) Both B and C (depends on Pandas version)

**Answer:** D
