// ============================================================
// Chapter 3 — Jupyter Notebook
// ============================================================

#import "../common.typ": *

= Jupyter Notebook

Jupyter Notebook provides an interactive, web-based environment for exploratory data analysis. It is the preferred tool of data scientists worldwide and the environment we will use throughout this course.

== Installing Jupyter

#codeblock[
```python
# With pip
pip install jupyterlab notebook

# With conda
conda install -c conda-forge jupyterlab
```
]

Launch the notebook server:
#codeblock[
```python
jupyter lab
```
]

This opens a browser window at #ic("http://localhost:8888").

#tip[Jupyter Lab is the modern successor to the classic Jupyter Notebook. It provides a tabbed interface, file browser, and terminal — all in the browser.]

== Notebook Interface

A notebook is a sequence of _cells_. Each cell can contain:

- *Code* — Python that executes in the kernel
- *Markdown* — formatted text, headings, images, equations
- *Raw* — unformatted text

=== Code Cells

Type Python code and press #ic("Shift+Enter") to execute:

#codeblock[
```python
import pandas as pd
df = pd.DataFrame({"a": [1, 2, 3]})
df.head()
```
]

Output appears immediately below the cell.

=== Markdown Cells

Markdown cells support headings, lists, tables, LaTeX, and more:

#codeblock[
```python
# Heading 1
## Heading 2

**bold** *italic* `inline code`

$$\\\\sum_{i=1}^{n} x_i$$

| ColA | ColB |
|------|------|
| 1    | 2    |
```
]

== Keyboard Shortcuts

| Shortcut | Mode | Action |
|---|---|---|
| #ic("Esc") | - | Enter command mode |
| #ic("Enter") | - | Enter edit mode |
| #ic("A") | command | Insert cell above |
| #ic("B") | command | Insert cell below |
| #ic("D D") | command | Delete cell |
| #ic("M") | command | Convert to markdown |
| #ic("Y") | command | Convert to code |
| #ic("Shift+Enter") | both | Run cell |
| #ic("Ctrl+S") | both | Save notebook |

== Magic Commands

IPython magic commands start with #ic("%") (line magic) or #ic("%%") (cell magic):

#codeblock[
```python
# Time execution of a statement
%timeit df["a"].sum()

# Time an entire cell
%%time
result = df["a"].sum()

# Display matplotlib inline
%matplotlib inline

# Run a shell command
!ls -la

# List all variables
%who
```
]

#note[The #ic("%matplotlib inline") magic is essential — it ensures plots appear directly below the code cell rather than in a separate window.]

== Working Efficiently

=== Tab Completion

Press #ic("Tab") after an object name to see available methods:

#codeblock[
```python
df.[Tab]  # shows head(), describe(), groupby(), etc.
```
]

=== Help / Docstrings

Press #ic("Shift+Tab") to view the docstring of a function:

#codeblock[
```python
pd.read_csv?  # also works: pd.read_csv()
```
]

=== Rich Display

Pandas DataFrames render as HTML tables automatically:

#codeblock[
```python
df = pd.DataFrame({"x": range(100)})
df  # renders as a scrollable table
```
]

== Best Practices for Notebooks

#warning[Notebooks can become a mess quickly. Follow these rules:]

=== Do:
- Use a clear, linear structure (imports → load → clean → analyse → plot)
- Name cells with markdown headings
- Restart the kernel and "Run All" before sharing
- Version control notebooks with #ic("nbconvert") or Jupytext
- Clear outputs before committing to git

=== Don't:
- Rely on hidden state (cells executed out of order)
- Use notebooks for production code
- Keep cells with errors in a final presentation
- Store large data files inside the notebook

=== Version Control for Notebooks

Because notebooks store output as JSON, they create terrible git diffs. Use one of these approaches:

#codeblock[
```python
# Strip outputs before commit
jupyter nbconvert --ClearOutputPreprocessor.enabled=True --to notebook --inplace notebook.ipynb

# Or use nbdime for better diffs
pip install nbdime
nbdiff notebook.ipynb
```
]

== Converting Notebooks to Scripts

#codeblock[
```python
# To Python
jupyter nbconvert --to script notebook.ipynb

# To HTML
jupyter nbconvert --to html notebook.ipynb

# To PDF (requires LaTeX)
jupyter nbconvert --to pdf notebook.ipynb
```
]

== JupyterLab Extensions

Extensions add functionality:
#codeblock[
```python
# Install extensions
pip install jupyterlab-git jupyterlab-spellchecker
jupyter lab build
```
]

Useful extensions:
- *jupyterlab-git* — Git integration in the UI
- *jupyterlab-spellchecker* — Spell-check markdown cells
- *ipywidgets* — Interactive sliders, dropdowns, buttons
- *jupyter-resource-usage* — Memory and CPU monitor
- *blackcellmagic* — Auto-format code cells with Black

== Summary

- Jupyter Notebook/Lab provides an interactive environment for data analysis.
- Cells contain code or markdown; #ic("Shift+Enter") runs them.
- Magic commands (#ic("%timeit"), #ic("%matplotlib inline")) extend functionality.
- Follow best practices to keep notebooks clean and reproducible.

== Exercises

1. Launch Jupyter Lab and create a new notebook.
2. Create a markdown cell with the title of this course and an introduction paragraph.
3. Create a code cell that imports pandas, NumPy, and matplotlib.
4. Load a CSV of your choice into a DataFrame and display #ic("df.head()").
5. Use #ic("%timeit") to compare #ic("sum()") on a Python list vs a NumPy array of the same size.
6. Convert your notebook to HTML and Python script using #ic("nbconvert").
