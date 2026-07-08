import pytest
import pandas as pd
import numpy as np
from io import StringIO

class TestReadCSV:
    def test_read_csv_from_string(self):
        csv_data = "a,b,c\n1,2,3\n4,5,6"
        df = pd.read_csv(StringIO(csv_data))
        assert df.shape == (2, 3)
        assert list(df.columns) == ['a', 'b', 'c']

    def test_read_csv_with_parse_dates(self):
        csv_data = "date,value\n2024-01-01,10\n2024-01-02,20"
        df = pd.read_csv(StringIO(csv_data), parse_dates=['date'])
        assert pd.api.types.is_datetime64_any_dtype(df['date'])

    def test_read_csv_usecols(self):
        csv_data = "a,b,c\n1,2,3\n4,5,6"
        df = pd.read_csv(StringIO(csv_data), usecols=['a', 'c'])
        assert list(df.columns) == ['a', 'c']

class TestReadJSON:
    def test_read_json_from_string(self):
        json_data = '[{"a": 1, "b": 2}, {"a": 3, "b": 4}]'
        df = pd.read_json(StringIO(json_data))
        assert df.shape == (2, 2)

class TestEncoding:
    def test_encoding_utf8(self):
        csv_data = "name,value\nAlice,10\nBob,20"
        df = pd.read_csv(StringIO(csv_data), encoding='utf-8')
        assert df.shape == (2, 2)

class TestChunking:
    def test_chunk_reading(self):
        csv_data = "a,b\n1,2\n3,4\n5,6\n7,8"
        chunks = pd.read_csv(StringIO(csv_data), chunksize=2)
        chunk_list = list(chunks)
        assert len(chunk_list) == 2
        assert chunk_list[0].shape == (2, 2)
