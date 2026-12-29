import pytest


class EntryCounter:
    def __init__(self):
        self.count = 0
    def __enter__(self):
        self.count += 1
    def __exit__(self, exc_type, exc_val, exc_tb):
        pass

def test_counts_entries():
    counter = EntryCounter()
    with counter:
        pass
    with counter:
        pass
    assert counter.count == 2

def test_exception_propagates():
    with pytest.raises(ValueError):
        counter = EntryCounter()
        with counter:
            pass
        with counter:
            raise ValueError
    assert counter.count == 2