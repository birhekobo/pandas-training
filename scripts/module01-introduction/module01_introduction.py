"""Module 01: Introduction to the Pandas Course.

This script checks the Python and Pandas versions, provides information
about the virtual environment, and prints the course overview.
"""

import sys
import platform
import importlib.metadata as metadata
from typing import NoReturn


def check_python_version() -> None:
    """Print the current Python version and system information."""
    print("=" * 60)
    print("Python Environment Information")
    print("=" * 60)
    print(f"Python Version  : {sys.version}")
    print(f"Implementation  : {platform.python_implementation()}")
    print(f"Platform        : {platform.platform()}")
    print(f"System          : {platform.system()} {platform.release()}")
    print(f"Machine         : {platform.machine()}")
    print(f"Processor       : {platform.processor()}")
    print(f"Executable      : {sys.executable}")
    print()


def check_pandas_version() -> None:
    """Print the Pandas version and underlying dependency versions."""
    try:
        import pandas as pd
        print("=" * 60)
        print("Pandas & Dependencies")
        print("=" * 60)
        print(f"Pandas        : {pd.__version__}")
        pd.show_versions(as_json=False)
    except ImportError:
        print("Pandas is not installed in this environment.")
    print()


def print_course_info() -> None:
    """Print the course overview and module list."""
    print("=" * 60)
    print("Course: Pandas for Data Analysis")
    print("=" * 60)
    print("A comprehensive introduction to Pandas for Python developers.")
    print()
    print("Course Modules:")
    modules: list[dict[str, str]] = [
        {"id": "01", "title": "Introduction & Setup"},
        {"id": "02", "title": "Python Refresher"},
        {"id": "03", "title": "Jupyter Notebook"},
        {"id": "04", "title": "Introduction to Pandas"},
        {"id": "05", "title": "Reading Data"},
        {"id": "06", "title": "Data Inspection"},
        {"id": "07", "title": "Data Cleaning"},
        {"id": "08", "title": "Data Manipulation"},
    ]
    for m in modules:
        print(f"  Module {m['id']}: {m['title']}")
    print()
    print(f"Total number of modules: {len(modules)}")
    print()


def print_venv_info() -> None:
    """Print information about the current virtual environment."""
    print("=" * 60)
    print("Virtual Environment Info")
    print("=" * 60)
    has_venv: bool = hasattr(sys, "real_prefix") or (
        hasattr(sys, "base_prefix") and sys.base_prefix != sys.prefix
    )
    print(f"Inside virtual environment: {has_venv}")
    print(f"Prefix : {sys.prefix}")
    if has_venv:
        print(f"Base   : {sys.base_prefix}")
    print()

    installed_packages: list[metadata.Distribution] = list(
        metadata.distributions()
    )
    print(f"Installed packages: {len(installed_packages)}")
    for dist in sorted(installed_packages, key=lambda d: d.metadata["Name"] or ""):
        name: str = dist.metadata["Name"] or "unknown"
        version: str = dist.metadata["Version"] or "0.0.0"
        print(f"  {name} == {version}")
    print()


def main() -> NoReturn:
    """Run all demonstrations for Module 01."""
    print("\n" + "=" * 60)
    print("MODULE 01: INTRODUCTION")
    print("=" * 60 + "\n")

    check_python_version()
    check_pandas_version()
    print_venv_info()
    print_course_info()

    print("Module 01 demonstration complete.")
    sys.exit(0)


if __name__ == "__main__":
    main()
