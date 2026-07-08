# Module 1 Assignment: Introduction & Setup

**Objective:** Set up your Python environment and verify that Pandas is installed and working correctly.

---

## Task 1: Environment Setup

1. Create a Python virtual environment for this course.
2. Install the required packages from `requirements.txt`.
3. Verify the installation by running a Python script that imports Pandas, NumPy, and Matplotlib.

## Task 2: Verify Installation

Write a Python script that:
1. Imports Pandas, NumPy, and Matplotlib.
2. Prints the version of each library.
3. Creates a simple Python list and converts it to a NumPy array.
4. Prints the array and its data type.

**Starter code:**
```python
import numpy as np
import pandas as pd
import matplotlib as mpl

print(f"Pandas version: {pd.__version__}")
print(f"NumPy version: {np.__version__}")
print(f"Matplotlib version: {mpl.__version__}")

data = [1, 2, 3, 4, 5]
arr = np.array(data)
print(f"Array: {arr}")
print(f"Data type: {arr.dtype}")
```

## Task 3: Hello Pandas

Create a simple Pandas Series from a list of your favorite numbers and print it.

## Submission Instructions

1. Save your script as `assignment_module01.py`.
2. Run the script and capture the output.
3. Submit both the script and output to your course repository.
4. Deadline: As specified by your instructor.
