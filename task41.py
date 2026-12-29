from contextlib import contextmanager

import pytest


@contextmanager
def temporary_dict_value(dictionary, key, value):
    if key in dictionary:
        old_value = dictionary[key]
        dictionary[key] = value
        try:
            yield
        finally:
            dictionary[key] = old_value
    else:
        dictionary[key] = value
        try:
            yield
        finally:
            if key in dictionary:
                dictionary.pop(key)

def test_restores_value():
    config = {"timeout": 10}
    with temporary_dict_value(config, "timeout", 30):
        assert config["timeout"] == 30
    assert config["timeout"] == 10

def test_removes_key():
    config = {"timeout": 10}
    with temporary_dict_value(config, "new_key", 30):
        assert config["new_key"] == 30
    assert config == {"timeout": 10}


def test_restores_on_error():
    config = {"timeout": 10}
    with pytest.raises(ValueError):
        with temporary_dict_value(config, "timeout", 30):
            assert config["timeout"] == 30
            raise ValueError
    assert config["timeout"] == 10


def test_removes_on_error():
    config = {"timeout": 10}
    with pytest.raises(ValueError):
        with temporary_dict_value(config, "new_key", 30):
            assert config["new_key"] == 30
            raise ValueError
    assert config == {"timeout": 10}
