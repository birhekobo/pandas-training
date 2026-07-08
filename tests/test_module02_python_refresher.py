import pytest
import pandas as pd
import numpy as np

class TestDataStructures:
    def test_list_creation(self):
        lst = [1, 2, 3, 4, 5]
        assert len(lst) == 5
        assert lst[0] == 1

    def test_dict_creation(self):
        d = {'a': 1, 'b': 2}
        assert d['a'] == 1
        assert d['b'] == 2

    def test_tuple_creation(self):
        t = (1, 2, 3)
        assert len(t) == 3
        assert t[1] == 2

class TestListComprehension:
    def test_squares(self):
        squares = [x ** 2 for x in range(1, 6)]
        assert squares == [1, 4, 9, 16, 25]

    def test_even_filter(self):
        evens = [x for x in range(10) if x % 2 == 0]
        assert evens == [0, 2, 4, 6, 8]

class TestNumPyBasics:
    def test_array_ops(self):
        a = np.array([1, 2, 3])
        b = np.array([4, 5, 6])
        assert (a + b == [5, 7, 9]).all()

    def test_random_array(self):
        arr = np.random.randn(100)
        assert len(arr) == 100

class TestFunctions:
    def test_simple_function(self):
        def add(a, b):
            return a + b
        assert add(2, 3) == 5
