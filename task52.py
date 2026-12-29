import time

import pytest


class ExecutionTimeLimit:
    def __init__(self, limit):
        self.limit = limit
    def __enter__(self):
        self.start = time.perf_counter()
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.result = time.perf_counter() - self.start
        if exc_type is None:
            if self.result > self.limit:
                raise TimeoutError

def test_within_limit():
    with ExecutionTimeLimit(0.3):
        time.sleep(0.2)

def test_times_out():
    with pytest.raises(TimeoutError):
        with ExecutionTimeLimit(0.1):
            time.sleep(0.2)

def test_keeps_error():
    with pytest.raises(ValueError):
        with ExecutionTimeLimit(0.1):
            time.sleep(0.2)
            raise ValueError

