import os
from contextlib import contextmanager

import pytest


@contextmanager
def change_directory(directory):
    old_dir = os.getcwd()
    os.chdir(directory)
    try:
        yield
    finally:
        os.chdir(old_dir)

def test_restores_cwd():
    old_value = os.getcwd()
    with change_directory(r"C:\Users\mikha\ProgrammingProject\test\ContextManagers"):
        assert os.getcwd() == r"C:\Users\mikha\ProgrammingProject\test\ContextManagers"
    assert os.getcwd() == old_value

def test_restores_on_error():
    old_value = os.getcwd()
    with pytest.raises(ValueError):
        with change_directory(r"C:\Users\mikha\ProgrammingProject\test\ContextManagers"):
            assert os.getcwd() == r"C:\Users\mikha\ProgrammingProject\test\ContextManagers"
            raise ValueError
    assert os.getcwd() == old_value
