import time

import pytest


class Timer:
    def __init__(self):
        self.elapsed = 0

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.elapsed = time.perf_counter() - self.start

def test_measures_elapsed():
    with Timer() as timer:
        time.sleep(0.1)
    assert timer.elapsed >= 0.1

def test_measures_on_error():
    with pytest.raises(ValueError):
        with Timer() as timer:
            time.sleep(0.1)
            raise ValueError
    assert timer.elapsed >= 0.1