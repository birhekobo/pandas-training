"""
Module 15: Exercises, Practice Questions, and Quiz
====================================================
Provides practice questions, coding exercises, challenge problems,
and quiz questions with answers for Pandas training.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Any


def practice_questions() -> None:
    """Print practice questions with descriptions."""
    try:
        print("\n" + "=" * 60)
        print("SECTION: PRACTICE QUESTIONS")
        print("=" * 60)

        questions: List[Dict[str, str]] = [
            {
                "q": "Q1: How do you create a DataFrame from a dictionary of lists?",
                "hint": "Hint: Use pd.DataFrame({'col': [values]})",
                "answer": "df = pd.DataFrame({'Name': ['Alice', 'Bob'], 'Age': [25, 30]})"
            },
            {
                "q": "Q2: How do you check for missing values?",
                "hint": "Hint: Think of a method that returns a boolean mask",
                "answer": "df.isnull().sum() or df.isna().sum()"
            },
            {
                "q": "Q3: What method removes duplicate rows?",
                "hint": "Hint: It's a method on DataFrame with keep parameter",
                "answer": "df.drop_duplicates()"
            },
            {
                "q": "Q4: How do you select rows where a column value > 50?",
                "hint": "Hint: Use boolean indexing",
                "answer": "df[df['column'] > 50]"
            },
            {
                "q": "Q5: What is the difference between .loc and .iloc?",
                "hint": "Hint: One uses labels, the other uses positions",
                "answer": ".loc uses label-based indexing, .iloc uses integer position-based indexing"
            },
        ]

        for i, item in enumerate(questions, 1):
            print(f"\n--- Question {i} ---")
            print(f"  {item['q']}")
            print(f"  {item['hint']}")
            print(f"  Answer: {item['answer']}")

        print("\n[PASS] practice_questions displayed.")
    except Exception as e:
        print(f"[FAIL] Error in practice_questions: {e}")


def coding_exercises() -> None:
    """Provide coding exercises with sample solutions."""
    try:
        print("\n" + "=" * 60)
        print("SECTION: CODING EXERCISES")
        print("=" * 60)

        exercises: List[Dict[str, Any]] = [
            {
                "title": "Exercise 1: Data Inspection",
                "description": "Load 'data.csv' and display shape, column names, and summary statistics.",
                "solution": (
                    "df = pd.read_csv('data.csv')\n"
                    "print(df.shape)\n"
                    "print(df.columns.tolist())\n"
                    "print(df.describe())"
                )
            },
            {
                "title": "Exercise 2: Filtering",
                "description": "Filter rows where Sales > 1000 and Region is 'East'.",
                "solution": (
                    "filtered = df[(df['Sales'] > 1000) & (df['Region'] == 'East')]\n"
                    "print(filtered)"
                )
            },
            {
                "title": "Exercise 3: GroupBy Aggregation",
                "description": "Group by 'Category' and compute total Sales and mean Price.",
                "solution": (
                    "result = df.groupby('Category').agg(\n"
                    "    Total_Sales=('Sales', 'sum'),\n"
                    "    Avg_Price=('Price', 'mean')\n"
                    ")\n"
                    "print(result)"
                )
            },
            {
                "title": "Exercise 4: Missing Values",
                "description": "Fill missing Age values with the median and drop rows where Email is missing.",
                "solution": (
                    "df['Age'] = df['Age'].fillna(df['Age'].median())\n"
                    "df = df.dropna(subset=['Email'])"
                )
            },
            {
                "title": "Exercise 5: Merge",
                "description": "Merge orders with customers on CustomerID using a left join.",
                "solution": (
                    "merged = pd.merge(orders, customers, on='CustomerID', how='left')\n"
                    "print(merged.head())"
                )
            },
        ]

        for ex in exercises:
            print(f"\n--- {ex['title']} ---")
            print(f"  Description: {ex['description']}")
            print(f"  Solution:\n{ex['solution']}")

        print("\n[PASS] coding_exercises displayed.")
    except Exception as e:
        print(f"[FAIL] Error in coding_exercises: {e}")


def challenge_problems() -> None:
    """Provide advanced challenge problems with solutions."""
    try:
        print("\n" + "=" * 60)
        print("SECTION: CHALLENGE PROBLEMS")
        print("=" * 60)

        challenges: List[Dict[str, Any]] = [
            {
                "title": "Challenge 1: Time Series Resampling",
                "description": "Resample daily temperature data to monthly averages and compute the difference from the previous month.",
                "solution": (
                    "monthly = df.set_index('Date').resample('ME')['Temp'].mean()\n"
                    "monthly_diff = monthly.diff()\n"
                    "print(pd.DataFrame({'Avg_Temp': monthly, 'Change': monthly_diff}))"
                )
            },
            {
                "title": "Challenge 2: Multi-Index Operations",
                "description": (
                    "Create a MultiIndex DataFrame with (Year, Region) and compute "
                    "the percentage change of Sales year-over-year for each region."
                ),
                "solution": (
                    "df = df.set_index(['Year', 'Region']).sort_index()\n"
                    "df['Sales_Pct_Change'] = df.groupby(level='Region')['Sales'].pct_change() * 100\n"
                    "print(df)"
                )
            },
            {
                "title": "Challenge 3: Custom Aggregation",
                "description": "Write a custom aggregation function that computes the range (max - min) and apply it via .agg().",
                "solution": (
                    "def value_range(x):\n"
                    "    return x.max() - x.min()\n"
                    "result = df.groupby('Category')['Value'].agg(['mean', 'std', value_range])\n"
                    "print(result)"
                )
            },
            {
                "title": "Challenge 4: Window Functions",
                "description": "Compute a 7-day rolling mean and expanding max for a time series, combining results.",
                "solution": (
                    "df['Rolling_Mean_7'] = df['Value'].rolling(7).mean()\n"
                    "df['Expanding_Max'] = df['Value'].expanding().max()\n"
                    "print(df[['Value', 'Rolling_Mean_7', 'Expanding_Max']].head(20))"
                )
            },
            {
                "title": "Challenge 5: Pivot Table with Margins",
                "description": "Create a pivot table with Region as index, Product as columns, Sum of Sales, including margins.",
                "solution": (
                    "pivot = pd.pivot_table(df, values='Sales', index='Region',\n"
                    "                       columns='Product', aggfunc='sum', margins=True)\n"
                    "print(pivot)"
                )
            },
        ]

        for ch in challenges:
            print(f"\n--- {ch['title']} ---")
            print(f"  Description: {ch['description']}")
            print(f"  Solution:\n{ch['solution']}")

        print("\n[PASS] challenge_problems displayed.")
    except Exception as e:
        print(f"[FAIL] Error in challenge_problems: {e}")


def quiz_questions() -> None:
    """Print quiz questions with multiple choice answers."""
    try:
        print("\n" + "=" * 60)
        print("SECTION: QUIZ QUESTIONS")
        print("=" * 60)

        quiz: List[Dict[str, Any]] = [
            {
                "q": "Q1: Which method is used to read a CSV file?",
                "options": ["a) pd.load_csv()", "b) pd.read_csv()", "c) pd.csv_read()", "d) pd.import_csv()"],
                "answer": "b) pd.read_csv()"
            },
            {
                "q": "Q2: What does df.head(10) return?",
                "options": ["a) Last 10 rows", "b) First 10 rows", "c) Random 10 rows", "d) First 10 columns"],
                "answer": "b) First 10 rows"
            },
            {
                "q": "Q3: Which axis=0 refers to in Pandas?",
                "options": ["a) Columns", "b) Both rows and columns", "c) Rows (index)", "d) Neither"],
                "answer": "c) Rows (index)"
            },
            {
                "q": "Q4: What does df.isnull().sum() do?",
                "options": [
                    "a) Counts total values",
                    "b) Counts missing values per column",
                    "c) Drops null values",
                    "d) Fills null values"
                ],
                "answer": "b) Counts missing values per column"
            },
            {
                "q": "Q5: Which merge type keeps all rows from both DataFrames?",
                "options": ["a) Inner", "b) Left", "c) Right", "d) Outer"],
                "answer": "d) Outer"
            },
            {
                "q": "Q6: What does .diff() do in time series?",
                "options": [
                    "a) Removes duplicates",
                    "b) Computes difference between consecutive elements",
                    "c) Shifts data forward",
                    "d) Computes moving average"
                ],
                "answer": "b) Computes difference between consecutive elements"
            },
            {
                "q": "Q7: How do you change a column data type to category?",
                "options": [
                    "a) df['col'].to_category()",
                    "b) df['col'].astype('category')",
                    "c) pd.to_category(df['col'])",
                    "d) df['col'].convert_dtypes('category')"
                ],
                "answer": "b) df['col'].astype('category')"
            },
            {
                "q": "Q8: What does reset_index() do?",
                "options": [
                    "a) Sets a new index",
                    "b) Resets the index to default integer index",
                    "c) Removes all indexes",
                    "d) Sorts by index"
                ],
                "answer": "b) Resets the index to default integer index"
            },
        ]

        for i, item in enumerate(quiz, 1):
            print(f"\n--- Quiz Question {i} ---")
            print(f"  {item['q']}")
            for opt in item["options"]:
                print(f"    {opt}")
            print(f"  Answer: {item['answer']}")

        print("\n[PASS] quiz_questions displayed.")
    except Exception as e:
        print(f"[FAIL] Error in quiz_questions: {e}")


def main() -> None:
    """Run all exercise and quiz demonstrations."""
    print("=" * 60)
    print("MODULE 15: EXERCISES, PRACTICE QUESTIONS, AND QUIZ")
    print("=" * 60)

    practice_questions()
    coding_exercises()
    challenge_problems()
    quiz_questions()

    print("\n" + "=" * 60)
    print("MODULE 15 DEMONSTRATIONS COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()
