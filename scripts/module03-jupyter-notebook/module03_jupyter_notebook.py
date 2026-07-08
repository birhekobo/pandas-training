"""Module 03: Jupyter Notebook Guide.

This script prints documentation about Jupyter Notebook usage including
markdown, code cells, keyboard shortcuts, magic commands, and widgets.
It serves as a reference guide — no actual Jupyter execution is performed.
"""

import sys
from typing import NoReturn


def print_notebook_overview() -> None:
    """Print an overview of what Jupyter Notebook is and its components."""
    print("=" * 60)
    print("Jupyter Notebook Overview")
    print("=" * 60)
    print("""
Jupyter Notebook is an open-source web application that allows you
to create and share documents containing live code, equations,
visualisations, and narrative text.

Key Components:
  - Notebook Server  : The backend kernel that executes code.
  - Notebook Client  : The browser-based UI for editing cells.
  - Kernel           : The computation engine (IPython for Python).
  - Cells            : Individual units of content (code or markdown).
  - Notebook file    : A .ipynb JSON file containing all cells & metadata.

Why Jupyter for Pandas?
  - Iterative exploration of data frames
  - Visual feedback with inline tables and plots
  - Mix documentation (markdown) with analysis (code)
  - Easy sharing via .ipynb files or exports (HTML, PDF, slides)
""")


def print_markdown_guide() -> None:
    """Print a guide to Markdown syntax used in Jupyter cells."""
    print("=" * 60)
    print("Markdown Cell Guide")
    print("=" * 60)
    print("""
Markdown is used for text formatting in Jupyter Notebooks.

| Element        | Syntax                    | Rendered              |
|----------------|---------------------------|-----------------------|
| Heading 1      | # Title                   | Large bold text       |
| Heading 2      | ## Section                | Medium bold text      |
| Heading 3      | ### Subsection            | Small bold text       |
| Bold           | **text**                  | text                  |
| Italic         | *text*                    | text                  |
| Code           | `code`                    | code (inline)         |
| Code Block     | ```python\nprint('hi')\n``` | Formatted code block |
| List (bullet)  | - item                    | Bullet point          |
| List (ordered) | 1. item                   | Numbered list         |
| Link           | [text](url)               | Clickable link        |
| Image          | ![alt](url)               | Embedded image        |
| Table          | | A | B |\n|---|---|    | Rendered table        |
| Horizontal rule| ---                       | Horizontal line       |
| Blockquote     | > quote                   | Indented quote        |
| LaTeX          | $x^2 + y^2$               | Math equation         |

LaTeX for equations: $E = mc^2$ or $$\\int_0^1 x^2 dx$$
""")


def print_code_cell_guide() -> None:
    """Print a guide to code cells and execution rules."""
    print("=" * 60)
    print("Code Cell Guide")
    print("=" * 60)
    print("""
Code cells contain Python (or other language) code that is executed
by the kernel.

Rules & Behaviour:
  - Each cell can contain multiple lines of code.
  - The last expression in a cell is automatically displayed
    (unless it ends with a semicolon).
  - Variables and functions defined in one cell are available in
    subsequent cells (shared namespace).
  - Cell execution order matters — cells can be run out of order.

Execution Modes:
  - Run        : Execute current cell and advance to the next.
  - Run All    : Execute all cells sequentially from the top.
  - Run Above  : Execute all cells above the current one.
  - Run Below  : Execute the current cell and all below.

Cell States:
  - [ ]        : Not yet run.
  - [*]        : Currently running.
  - [n]        : Ran in the nth execution session.

Display Semantics:
  - Use print() for explicit output.
  - Use display() from IPython.display for rich output (HTML, images).
  - The last value of the cell is shown unless suppressed with ;
""")


def print_shortcuts() -> None:
    """Print the most useful Jupyter keyboard shortcuts."""
    print("=" * 60)
    print("Keyboard Shortcuts")
    print("=" * 60)
    print("""
Jupyter has two modes:
  - Command Mode  : Press Esc to enter (blue cell border).
  - Edit Mode     : Press Enter to enter (green cell border).

Command Mode Shortcuts (blue border):
  -----------------------------------------------------------------
  Key            | Action
  -----------------------------------------------------------------
  Enter          | Enter edit mode
  Shift + Enter  | Run cell, select below
  Ctrl + Enter   | Run cell, stay on same cell
  Alt + Enter    | Run cell, insert below
  A              | Insert cell above
  B              | Insert cell below
  X              | Cut selected cell
  C              | Copy selected cell
  V              | Paste cell below
  D, D           | Delete selected cell (double tap D)
  Z              | Undo cell deletion
  Shift + M      | Merge selected cells
  L              | Toggle line numbers
  S              | Save notebook
  H              | Show keyboard shortcuts help
  Y              | Change cell to Code
  M              | Change cell to Markdown
  R              | Change cell to Raw
  I, I           | Interrupt kernel (double tap I)
  0, 0           | Restart kernel (double tap 0)
  -----------------------------------------------------------------

Edit Mode Shortcuts (green border):
  -----------------------------------------------------------------
  Key            | Action
  -----------------------------------------------------------------
  Esc            | Enter command mode
  Tab            | Code completion or indent
  Shift + Tab    | Show function signature / docstring
  Ctrl + /       | Toggle comment on selected lines
  Ctrl + ]       | Indent
  Ctrl + [       | Dedent
  Ctrl + Z       | Undo
  Ctrl + Shift+Z| Redo
  Ctrl + Home    | Go to beginning of cell
  Ctrl + End     | Go to end of cell
  -----------------------------------------------------------------
""")


def print_magic_commands() -> None:
    """Print IPython magic commands relevant to Pandas workflows."""
    print("=" * 60)
    print("IPython Magic Commands")
    print("=" * 60)
    print("""
Magics are special commands that extend the notebook functionality.
Use % for line magics and %% for cell magics.

Line Magics (prefix one line):
  -----------------------------------------------------------------
  Command           | Description
  -----------------------------------------------------------------
  %run script.py    | Run a Python script in the notebook namespace
  %load file.py     | Load a script into a cell
  %time statement   | Time the execution of a single statement
  %timeit stmt      | Time repeated execution (more accurate)
  %who              | List all variables in the namespace
  %whos             | List variables with type & size info
  %history          | Show command history
  %pwd              | Show current working directory
  %ls               | List files in current directory
  %cd path          | Change directory
  %matplotlib inline| Enable inline plotting
  %precision 3      | Set float display precision
  %debug            | Enter post-mortem debugger after an exception
  %pinfo function   | Show function signature & docstring (same as ?)
  -----------------------------------------------------------------

Cell Magics (prefix entire cell):
  -----------------------------------------------------------------
  Command              | Description
  -----------------------------------------------------------------
  %%time               | Time the entire cell
  %%timeit             | Time repeated execution of the whole cell
  %%bash               | Run the cell with bash (OS shell)
  %%writefile file.py  | Write cell content to a file
  %%capture            | Capture stdout/stderr from the cell
  %%python             | Force Python execution (for multi-language)
  %%html               | Render cell content as HTML
  %%latex              | Render cell content as LaTeX
  %%markdown           | Render cell content as Markdown
  %%javascript         | Run cell as JavaScript
  -----------------------------------------------------------------

Useful for Pandas:
  %time df.groupby('col').mean()    # Quick timing
  %who                               # See current DataFrames
  %matplotlib inline                  # Show plots in notebook
""")


def print_widgets_info() -> None:
    """Print information about Jupyter interactive widgets (ipywidgets)."""
    print("=" * 60)
    print("Interactive Widgets (ipywidgets)")
    print("=" * 60)
    print("""
ipywidgets provide interactive HTML widgets for Jupyter notebooks.

Installation:
  pip install ipywidgets
  jupyter nbextension enable --py widgetsnbextension

Common Widgets:
  -----------------------------------------------------------------
  Widget              | Import                          | Description
  -----------------------------------------------------------------
  IntSlider           | widgets.IntSlider(...)          | Integer slider
  FloatSlider         | widgets.FloatSlider(...)        | Float slider
  Dropdown            | widgets.Dropdown(options=...)   | Drop-down menu
  Text                | widgets.Text(value='')          | Text input
  Button              | widgets.Button(description='')  | Clickable button
  Checkbox            | widgets.Checkbox(value=False)   | Boolean checkbox
  SelectMultiple      | widgets.SelectMultiple(...)     | Multi-select list
  DatePicker          | widgets.DatePicker(...)         | Date selector
  Output              | widgets.Output()                | Output area
  VBox / HBox         | widgets.VBox([...])             | Layout containers
  Tab                 | widgets.Tab([...])              | Tabbed interface
  -----------------------------------------------------------------

Basic pattern:
  from ipywidgets import interact, IntSlider

  @interact(x=IntSlider(min=0, max=10, value=5))
  def f(x):
      print(f"x = {x}, x^2 = {x**2}")

Widgets integrate with Pandas for interactive filtering, plotting,
and data exploration without writing repeated code.
""")


def main() -> NoReturn:
    """Print all Jupyter Notebook reference information."""
    print("\n" + "=" * 60)
    print("MODULE 03: JUPYTER NOTEBOOK")
    print("=" * 60 + "\n")

    print_notebook_overview()
    print_markdown_guide()
    print_code_cell_guide()
    print_shortcuts()
    print_magic_commands()
    print_widgets_info()

    print("Module 03 guide complete.")
    sys.exit(0)


if __name__ == "__main__":
    main()
