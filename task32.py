import pytest

class ValueContext:
    def __init__(self, value):
        self.value = value
    def __enter__(self):
        return self.value
    def __exit__(self, exc_type, exc_val, exc_tb):
        pass

def test_as_value():
    with ValueContext([100]) as value:
        print(value)
    assert value == [100]

def test_exception_propagates():
    with pytest.raises(ValueError):
        with ValueContext(100) as value:
            raise ValueError()

