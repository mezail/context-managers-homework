from contextlib import contextmanager

import pytest


@contextmanager
def test_user(database, key, value):
    if key in database:
        raise ValueError
    database[key] = value
    try:
        yield value
    finally:
        if key in database:
            database.pop(key)
test_user.__test__ = False
database = {}

def test_creates_user():
    with test_user(database, 123, "Alex") as user:
        assert  user == "Alex"
        assert 123 in database
    assert 123 not in database

def test_cleans_on_error():
    with pytest.raises(ValueError):
        with test_user(database, 123, "Alex") as user:
            assert 123 in database
            raise ValueError
    assert 123 not in database

def test_rejects_duplicate():
    database1 = {456: 'Misha'}
    with pytest.raises(ValueError):
        with test_user(database1, 456, "Alex") as user:
            pass
    assert 456 in database1
    assert database1[456] == "Misha"

