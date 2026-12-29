import pytest


class ExceptionLogger:
    def __init__(self, prefix = None):
        self.prefix = prefix
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):

        if exc_type is not None:
            if self.prefix:
                print(f"{self.prefix} {exc_type.__name__}: {exc_val}")
            else:
                print(f"{exc_type.__name__}: {exc_val}")

def test_logs_error_prefix(capsys):
    with pytest.raises(ValueError):
        with ExceptionLogger("[ERROR]"):
            raise ValueError("Invalid data")
    assert capsys.readouterr().out == "[ERROR] ValueError: Invalid data\n"

def test_logs_error(capsys):
    with pytest.raises(ValueError):
        with ExceptionLogger():
            raise ValueError("Invalid data")
    assert capsys.readouterr().out == "ValueError: Invalid data\n"

def test_silent_on_success(capsys):
    with ExceptionLogger():
        pass
    assert capsys.readouterr().out == ""
