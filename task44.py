import os
from contextlib import contextmanager
from tempfile import NamedTemporaryFile

import pytest


@contextmanager
def temporary_text_file(text):
    file = NamedTemporaryFile(mode='w+', suffix='.txt', delete=False)
    try:
        file.write(text)
        file.close()
        yield file.name
    finally:
        if not file.closed:
            file.close()
        os.remove(file.name)

def test_removes_file():
    with temporary_text_file("Hello") as path:
        with open(path) as file:
            assert file.read() == "Hello"
    assert not os.path.exists(path)

def test_removes_on_error():
    with pytest.raises(ValueError):
        with temporary_text_file("Hello") as path:
            assert os.path.exists(path)
            raise ValueError
    assert not os.path.exists(path)

