// ============================================================
// Chapter 2 — Python Refresher
// ============================================================

#import "../common.typ": *

= Python Refresher

Before diving head-first into pandas, we need a solid foundation in core Python. This chapter covers everything you need to follow the rest of the book.

== Built-in Data Types

Python has four built-in collection types you will use daily with pandas:

=== Lists

Ordered, mutable sequences:

#codeblock[
```python
fruits = ["apple", "banana", "cherry"]
fruits.append("date")
fruits[0]        # "apple"
fruits[-1]       # "date"
fruits[1:3]      # ["banana", "cherry"]
len(fruits)      # 4
```
]

=== Tuples

Ordered, immutable sequences — useful for multi-index keys:

#codeblock[
```python
point = (3, 4)
x, y = point     # unpacking
# point[0] = 5   # error — tuples are immutable
```
]

=== Dictionaries

Key-value mappings — the backbone of pandas Series and DataFrame construction:

#codeblock[
```python
person = {
    "name": "Alice",
    "age": 30,
    "city": "London",
}
print(person["name"])       # Alice
person["salary"] = 75000    # add key
for k, v in person.items():
    print(k, v)
```
]

=== Sets

Unordered collections of unique elements — great for membership tests and deduplication:

#codeblock[
```python
ids = {101, 102, 103, 101}
print(ids)               # {101, 102, 103}
print(102 in ids)        # True
```
]

== Comprehensions

Comprehensions are Python's elegant way to build collections:

#codeblock[
```python
# List comprehension
squares = [x**2 for x in range(10)]

# Dict comprehension
square_map = {x: x**2 for x in range(5)}

# Set comprehension
even_squares = {x**2 for x in range(10) if x % 2 == 0}

# Generator (lazy)
sum_of_squares = sum(x**2 for x in range(100_000))
```
])

== Functions

Define reusable logic:

#codeblock[
```python
def describe(seq):
    \"\"\"Return summary statistics for a sequence.\"\"\"
    n = len(seq)
    mean = sum(seq) / n
    variance = sum((x - mean)**2 for x in seq) / n
    return {
        "n": n,
        "mean": mean,
        "std": variance**0.5,
        "min": min(seq),
        "max": max(seq),
    }

print(describe([1, 2, 3, 4, 5]))
```
]

=== Lambda Functions

Anonymous functions for one-liners — heavily used in pandas:

#codeblock[
```python
double = lambda x: x * 2
print(double(5))            # 10

# In pandas this would be:
# df["col"].apply(lambda x: x * 2)
```
]

== Working with NumPy

NumPy provides the array foundation for pandas. Install it with #ic("pip install numpy").

=== Arrays

#codeblock[
```python
import numpy as np

arr = np.array([1, 2, 3, 4, 5])
print(arr * 2)         # element-wise: [2, 4, 6, 8, 10]
print(arr.mean())      # 3.0
print(arr.sum())       # 15

# 2D array (matrix)
mat = np.array([[1, 2], [3, 4]])
print(mat.T)           # transpose
```
]

=== Vectorisation

The key performance secret — avoid Python loops:

#codeblock[
```python
# Slow — Python loop
result = [x * 2 for x in range(1_000_000)]

# Fast — NumPy vectorised
arr = np.arange(1_000_000)
result = arr * 2
```
]

#tip[Vectorised operations run in C, _not_ Python. They are 10–100× faster than loops.]

=== Random Numbers

#codeblock[
```python
np.random.seed(42)           # reproducible
rand_vals = np.random.randn(1000)  # standard normal
integers  = np.random.randint(0, 100, 50)
choice    = np.random.choice(["a", "b", "c"], size=10)
```
]

== File I/O Basics

#codeblock[
```python
# Reading text files
with open("data.csv", "r") as f:
    lines = f.readlines()

# Writing
with open("output.txt", "w") as f:
    f.write("Hello, world!\\n")
```
]

== Error Handling

#codeblock[
```python
try:
    df = pd.read_csv("missing.csv")
except FileNotFoundError:
    print("File not found!")
except pd.errors.EmptyDataError:
    print("File is empty!")
else:
    print("File loaded successfully")
finally:
    print("Done")
```
]

#warning[Always wrap file I/O in try/except blocks. Missing files and corrupt data are the most common sources of pipeline failures.]

== Modules and Imports

#codeblock[
```python
# Standard library
import os
import sys
from pathlib import Path
from collections import defaultdict

# Third-party
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Your own modules
from my_utils import clean_data
```
]

== Summary

- Python lists, dicts, tuples, and sets are essential building blocks.
- Comprehensions provide concise collection construction.
- NumPy arrays offer fast, vectorised operations.
- Functions, lambdas, and error handling form the glue of any analysis script.

== Exercises

1. Write a list comprehension that generates the first 20 Fibonacci numbers.
2. Create a NumPy array of shape (100, 3) filled with random normal values. Compute the mean of each column.
3. Write a function that takes a list of numbers and returns a dictionary of {min, max, mean, median, std}.
4. Use #ic("np.random.choice") to simulate 10,000 coin flips and calculate the proportion of heads.
5. Read a text file line by line and count word frequencies with a dictionary.
