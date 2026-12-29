from contextlib import contextmanager

import pytest


@contextmanager
def simple_context():
    print("Entering")
    try:
        yield
    finally:
        print("Exiting")

def test_enter_exit(capsys):
    with simple_context():
        print("Inside")
    assert capsys.readouterr().out == "Entering\nInside\nExiting\n"

def test_exit_on_error(capsys):
    with pytest.raises(ValueError):
        with simple_context():
            print("Inside")
            raise ValueError
    assert capsys.readouterr().out == "Entering\nInside\nExiting\n"
