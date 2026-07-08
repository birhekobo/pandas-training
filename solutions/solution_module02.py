"""
Module 2 Solution: Python Refresher
------------------------------------
Review Python fundamentals needed for Pandas: data structures,
control flow, functions, list comprehensions, and NumPy basics.
"""

import numpy as np
from typing import List, Optional

print("=" * 60)
print("TASK 1: Lists, Tuples, Dictionaries, Sets")
print("=" * 60)

lst: List[int] = [1, 2, 3, 4, 5]
tup: tuple = (10, 20, 30)
dct: dict = {'a': 1, 'b': 2, 'c': 3}
st: set = {1, 2, 3, 4, 5}

print(f"List: {lst}, type: {type(lst).__name__}")
print(f"Tuple: {tup}, type: {type(tup).__name__}")
print(f"Dict: {dct}, type: {type(dct).__name__}")
print(f"Set: {st}, type: {type(st).__name__}")

print("\n" + "=" * 60)
print("TASK 2: List Comprehensions")
print("=" * 60)

squares: List[int] = [x ** 2 for x in range(1, 11)]
evens: List[int] = [x for x in range(1, 21) if x % 2 == 0]
print(f"Squares 1-10: {squares}")
print(f"Evens 1-20: {evens}")

print("\n" + "=" * 60)
print("TASK 3: Functions with Type Hints")
print("=" * 60)

def celsius_to_fahrenheit(c: float) -> float:
    return (c * 9 / 5) + 32

def fahrenheit_to_celsius(f: float) -> float:
    return (f - 32) * 5 / 9

print(f"0°C = {celsius_to_fahrenheit(0):.1f}°F")
print(f"100°C = {celsius_to_fahrenheit(100):.1f}°F")
print(f"32°F = {fahrenheit_to_celsius(32):.1f}°C")
print(f"212°F = {fahrenheit_to_celsius(212):.1f}°C")

print("\n" + "=" * 60)
print("TASK 4: NumPy Basics")
print("=" * 60)

arr1: np.ndarray = np.array([1, 2, 3, 4, 5])
arr2: np.ndarray = np.random.randn(100)
print(f"Array: {arr1}, dtype: {arr1.dtype}, shape: {arr1.shape}")
print(f"Random array - mean: {arr2.mean():.3f}, std: {arr2.std():.3f}")

matrix: np.ndarray = np.arange(9).reshape(3, 3)
print(f"Matrix:\n{matrix}")
print(f"Matrix * 2:\n{matrix * 2}")
print(f"Matrix sum: {matrix.sum()}, mean: {matrix.mean():.1f}")

print("\nAll Python refresher tasks completed successfully.")
