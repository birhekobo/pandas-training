"""Module 02: Python Refresher.

A comprehensive review of core Python concepts including variables,
data types, operators, functions, loops, and built-in data structures.
"""

import os
import sys
import tempfile
from typing import Any, Callable, NoReturn


def demonstrate_variables() -> None:
    """Show variable assignment, dynamic typing, and naming conventions."""
    print("=" * 60)
    print("Variables & Assignment")
    print("=" * 60)
    a: int = 10
    b: float = 3.14
    c: str = "Hello, Pandas!"
    d: bool = True
    print(f"a = {a} ({type(a).__name__})")
    print(f"b = {b} ({type(b).__name__})")
    print(f"c = {c} ({type(c).__name__})")
    print(f"d = {d} ({type(d).__name__})")

    x: int = 5
    y: int = x
    x = 10
    print(f"\nReassignment: x = {x}, y = {y} (y is unchanged)")
    print(f"x is y? {x is y}")
    print()


def demonstrate_data_types() -> None:
    """Show Python's built-in data types and type conversion."""
    print("=" * 60)
    print("Data Types & Conversion")
    print("=" * 60)
    examples: list[tuple[Any, str]] = [
        (42, "int"),
        (3.14159, "float"),
        (2 + 3j, "complex"),
        ("Hello", "str"),
        (True, "bool"),
        (None, "NoneType"),
        ([1, 2, 3], "list"),
        ((1, 2, 3), "tuple"),
        ({1, 2, 3}, "set"),
        ({"a": 1}, "dict"),
    ]
    for value, expected in examples:
        print(f"{str(value):20s} -> {type(value).__name__:10s} (expected: {expected})")

    print("\nType Conversion:")
    print(f"  int('42')    = {int('42')}")
    print(f"  float('3.14') = {float('3.14')}")
    print(f"  str(100)     = {str(100)}")
    print(f"  bool(1)      = {bool(1)}")
    print(f"  bool(0)      = {bool(0)}")
    print()


def demonstrate_operators() -> None:
    """Show arithmetic, comparison, logical, and membership operators."""
    print("=" * 60)
    print("Operators")
    print("=" * 60)
    a, b = 10, 3
    print(f"a = {a}, b = {b}")
    print(f"  Addition       : a + b = {a + b}")
    print(f"  Subtraction    : a - b = {a - b}")
    print(f"  Multiplication : a * b = {a * b}")
    print(f"  Division       : a / b = {a / b}")
    print(f"  Floor Division : a // b = {a // b}")
    print(f"  Modulus        : a % b = {a % b}")
    print(f"  Power          : a ** b = {a ** b}")

    print("\nComparison:")
    print(f"  a == b : {a == b}")
    print(f"  a != b : {a != b}")
    print(f"  a > b  : {a > b}")
    print(f"  a < b  : {a < b}")

    print("\nLogical:")
    print(f"  True and False : {True and False}")
    print(f"  True or False  : {True or False}")
    print(f"  not True       : {not True}")

    print("\nMembership:")
    print(f"  3 in [1, 2, 3]     : {3 in [1, 2, 3]}")
    print(f"  'a' in 'hello'    : {'a' in 'hello'}")
    print()


def demonstrate_functions() -> None:
    """Show function definition, arguments, return values, and scope."""
    print("=" * 60)
    print("Functions")
    print("=" * 60)

    def add(x: int, y: int) -> int:
        """Add two integers and return the result."""
        return x + y

    def greet(name: str, greeting: str = "Hello") -> str:
        """Return a greeting string with optional custom greeting."""
        return f"{greeting}, {name}!"

    def sum_all(*args: int) -> int:
        """Sum an arbitrary number of arguments."""
        return sum(args)

    print(f"  add(5, 3)            = {add(5, 3)}")
    print(f"  greet('Alice')       = {greet('Alice')}")
    print(f"  greet('Bob', 'Hi')   = {greet('Bob', 'Hi')}")
    print(f"  sum_all(1, 2, 3, 4)  = {sum_all(1, 2, 3, 4)}")

    double: Callable[[int], int] = lambda x: x * 2
    print(f"  lambda double(10)    = {double(10)}")
    print()


def demonstrate_loops() -> None:
    """Show for loops, while loops, and loop control statements."""
    print("=" * 60)
    print("Loops")
    print("=" * 60)
    print("For loop over range:")
    for i in range(5):
        print(f"  i = {i}")

    print("\nFor loop over list:")
    fruits: list[str] = ["apple", "banana", "cherry"]
    for fruit in fruits:
        print(f"  {fruit}")

    print("\nFor loop with enumerate:")
    for idx, fruit in enumerate(fruits):
        print(f"  [{idx}] {fruit}")

    print("\nWhile loop:")
    count: int = 0
    while count < 3:
        print(f"  count = {count}")
        count += 1

    print("\nBreak and Continue:")
    for i in range(10):
        if i == 3:
            continue
        if i == 7:
            break
        print(f"  {i}", end="")
    print()
    print()


def demonstrate_lists() -> None:
    """Show list creation, indexing, slicing, and methods."""
    print("=" * 60)
    print("Lists")
    print("=" * 60)
    nums: list[int] = [10, 20, 30, 40, 50]
    print(f"  nums             = {nums}")
    print(f"  nums[0]          = {nums[0]}")
    print(f"  nums[-1]         = {nums[-1]}")
    print(f"  nums[1:3]        = {nums[1:3]}")
    print(f"  nums[::-1]       = {nums[::-1]}")

    nums.append(60)
    print(f"  after append(60) = {nums}")
    popped: int = nums.pop()
    print(f"  pop() -> {popped}, nums = {nums}")
    nums.sort(reverse=True)
    print(f"  sorted desc      = {nums}")
    print(f"  len(nums)        = {len(nums)}")
    print()


def demonstrate_tuples() -> None:
    """Show tuple creation, immutability, and unpacking."""
    print("=" * 60)
    print("Tuples")
    print("=" * 60)
    point: tuple[int, int] = (3, 4)
    print(f"  point = {point}")
    x, y = point
    print(f"  unpacked: x = {x}, y = {y}")

    coordinates: tuple[int, int, str] = (10, 20, "NE")
    print(f"  coordinates = {coordinates}")
    print(f"  coordinates[0] = {coordinates[0]}")
    print(f"  len(coordinates) = {len(coordinates)}")

    single: tuple[int] = (5,)
    print(f"  single element tuple = {single}")
    print()


def demonstrate_dicts() -> None:
    """Show dictionary creation, access, modification, and methods."""
    print("=" * 60)
    print("Dictionaries")
    print("=" * 60)
    person: dict[str, Any] = {
        "name": "Alice",
        "age": 30,
        "city": "New York",
    }
    print(f"  person = {person}")
    print(f"  person['name']    = {person['name']}")
    print(f"  person.get('age') = {person.get('age')}")

    person["job"] = "Engineer"
    print(f"  after add job     = {person}")

    print(f"  keys   = {list(person.keys())}")
    print(f"  values = {list(person.values())}")
    print(f"  items  = {list(person.items())}")

    for key, value in person.items():
        print(f"    {key}: {value}")
    print()


def demonstrate_sets() -> None:
    """Show set creation, operations, and methods."""
    print("=" * 60)
    print("Sets")
    print("=" * 60)
    a: set[int] = {1, 2, 3, 4, 5}
    b: set[int] = {4, 5, 6, 7, 8}
    print(f"  a          = {a}")
    print(f"  b          = {b}")
    print(f"  union      = {a | b}")
    print(f"  intersection = {a & b}")
    print(f"  difference = {a - b}")
    print(f"  symmetric  = {a ^ b}")

    a.add(6)
    print(f"  after add(6) = {a}")
    a.discard(1)
    print(f"  after discard(1) = {a}")
    print(f"  3 in a = {3 in a}")
    print()


def demonstrate_file_handling() -> None:
    """Show reading from and writing to files."""
    print("=" * 60)
    print("File Handling")
    print("=" * 60)

    tmpdir: str = tempfile.gettempdir()
    filepath: str = os.path.join(tmpdir, "pandas_demo_sample.txt")

    try:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write("Line 1: Hello, Pandas!\n")
            f.write("Line 2: File handling demo\n")
            f.write("Line 3: Goodbye!\n")
        print(f"  Written to: {filepath}")

        with open(filepath, "r", encoding="utf-8") as f:
            content: str = f.read()
        print(f"  Read content:\n{content}")

        with open(filepath, "a", encoding="utf-8") as f:
            f.write("Line 4: Appended!\n")
        print("  Appended a line.")

        with open(filepath, "r", encoding="utf-8") as f:
            lines: list[str] = f.readlines()
        print(f"  Read lines: {lines}")

    except OSError as e:
        print(f"  File I/O error: {e}")
    finally:
        if os.path.exists(filepath):
            os.remove(filepath)
            print(f"  Cleaned up: {filepath}")
    print()


def main() -> NoReturn:
    """Run all Python refresher demonstrations."""
    print("\n" + "=" * 60)
    print("MODULE 02: PYTHON REFRESHER")
    print("=" * 60 + "\n")

    demonstrate_variables()
    demonstrate_data_types()
    demonstrate_operators()
    demonstrate_functions()
    demonstrate_loops()
    demonstrate_lists()
    demonstrate_tuples()
    demonstrate_dicts()
    demonstrate_sets()
    demonstrate_file_handling()

    print("Module 02 demonstration complete.")
    sys.exit(0)


if __name__ == "__main__":
    main()
