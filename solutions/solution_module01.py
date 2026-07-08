"""
Module 1 Solution: Introduction & Setup
----------------------------------------
Verify Python and Pandas installation and create basic Pandas objects.
"""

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

s = pd.Series([10, 20, 30, 40, 50], name='favorites')
print(f"Pandas Series:\n{s}")

print("Module 1 setup verification completed successfully.")
