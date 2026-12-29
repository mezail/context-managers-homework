from contextlib import ExitStack

import pytest


def close_file():
    print("file closed")

def clean_cache():
    print("cleaning cache")

def delete_entity():
    print("deleting entity")

def process_resources(is_exception = False):
    with ExitStack() as stack:
        stack.callback(close_file)
        stack.callback(delete_entity)
        stack.callback(clean_cache)
        if is_exception:
            raise ValueError

def test_cleanup_order(capsys):
    process_resources()
    assert capsys.readouterr().out == "cleaning cache\ndeleting entity\nfile closed\n"

def test_cleanup_on_error(capsys):
    with pytest.raises(ValueError):
        process_resources(True)
    assert capsys.readouterr().out == "cleaning cache\ndeleting entity\nfile closed\n"