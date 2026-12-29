import pytest


class IgnoreExceptions:
    def __init__(self,*args):
        self.exceptions = args

    def __enter__(self):
        return self

    def __exit__(self,exc_type,exc_value,traceback):
        if exc_type is not None:
            for exception in self.exceptions:
                if issubclass(exc_type,exception):
                    return True
        return False

def test_suppose_allowed():
    with IgnoreExceptions(ValueError, LookupError):
        raise KeyError("Invalid")
    with IgnoreExceptions(ValueError, LookupError):
        raise ValueError("Invalid")

def test_propagates_other():
    with pytest.raises(ValueError):
        with IgnoreExceptions(LookupError):
            raise ValueError("Invalid")

