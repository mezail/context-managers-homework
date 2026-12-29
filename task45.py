from contextlib import contextmanager, ExitStack
from unittest.mock import patch
import pytest


@contextmanager
def open_files(paths):
    files = []
    with ExitStack() as stack:
        for path in paths:
            file = stack.enter_context(open(path))
            files.append(file)
        yield files

def test_closes_files():
    with open_files(["a.txt", "b.txt"]) as files:
        for file in files:
            assert file.read() == ""
    for file in files:
        assert file.closed
    assert len(files) == 2

def test_closes_on_open_error():
    first_file = open("a.txt")
    with pytest.raises(FileNotFoundError):
        with patch("builtins.open", side_effect=[first_file, FileNotFoundError]):
            with open_files(["a.txt", "c.txt"]) as files:
                pass
    assert first_file.closed
