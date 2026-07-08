"""
Module 3 Solution: Jupyter Notebook
------------------------------------
Practice notebook cells, Markdown, and interactive features.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("=" * 60)
print("TASK 1: Markdown and Code Cells")
print("=" * 60)

print("Demonstrating code cell execution in a notebook environment.")
print("You can create markdown cells with headings, bullet lists, and equations.")

print("\n" + "=" * 60)
print("TASK 2: Inline Visualization")
print("=" * 60)

x: np.ndarray = np.linspace(0, 10, 100)
y: np.ndarray = np.sin(x)
plt.figure(figsize=(8, 4))
plt.plot(x, y, color='steelblue', linewidth=2)
plt.title('Sine Wave')
plt.xlabel('x')
plt.ylabel('sin(x)')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('sine_wave.png', dpi=100)
plt.close()
print("Sine wave plot saved as 'sine_wave.png'.")

print("\n" + "=" * 60)
print("TASK 3: Interactive Widgets Placeholder")
print("=" * 60)

print("In Jupyter Notebook, use ipywidgets for interactivity:")
print("  @interact(x=(0, 10, 0.1)")
print("  def plot_sine(x):")
print("      plt.plot(np.linspace(0, x, 100), np.sin(np.linspace(0, x, 100)))")

print("\n" + "=" * 60)
print("TASK 4: Magic Commands Demo")
print("=" * 60)

print("Common Jupyter magic commands:")
print("  %timeit  - time a statement")
print("  %who     - list all variables")
print("  %whos    - list variables with details")
print("  %matplotlib inline - display plots inline")
print("  %%bash   - run bash commands in a cell")
print("  %%writefile - write cell contents to a file")

print("\nAll Jupyter Notebook tasks completed successfully.")
