from contextlib import contextmanager
import time

import pytest


@contextmanager
def measure_time(operation_name):
    start = time.perf_counter()
    try:
        yield
    finally:
        result = time.perf_counter() - start
        print(f"{operation_name}: {result}")

def test_print_duration(capsys):
    with measure_time("API request"):
        time.sleep(0.1)
    text = capsys.readouterr().out
    result = text.split(": ")
    timer = float(result[1])
    assert "API request" in text
    assert timer >= 0.1

def test_measures_on_error(capsys):
    with pytest.raises(ValueError):
        with measure_time("API request"):
            time.sleep(0.1)
            raise ValueError
    text = capsys.readouterr().out
    result = text.split(": ")
    timer = float(result[1])
    assert "API request" in text
    assert timer >= 0.1


