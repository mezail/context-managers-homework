from contextlib import contextmanager
import os

import pytest


@contextmanager
def temporary_env(setting_name, mode):
    if os.environ.get(setting_name) is None:
        os.environ[setting_name] = mode
        try:
            yield
        finally:
            if os.environ.get(setting_name) is not None:
                os.environ.pop(setting_name)
    else:
        old_value = os.environ.get(setting_name)
        os.environ[setting_name] = mode
        try:
            yield
        finally:
            os.environ[setting_name] = old_value

def test_removes_value():
    with temporary_env("TEST_MODE", "enabled"):
        assert os.environ.get("TEST_MODE") == "enabled"
    assert os.environ.get("TEST_MODE") is None

def test_restores_value():
    os.environ["TEST_MODE"] = "disabled"
    with temporary_env("TEST_MODE", "enabled"):
        assert os.environ.get("TEST_MODE") == "enabled"
    assert os.environ.get("TEST_MODE") == "disabled"
    os.environ.pop("TEST_MODE")

def test_removes_value_on_error():
    with pytest.raises(ValueError):
        with temporary_env("TEST_MODE", "enabled"):
            assert os.environ.get("TEST_MODE") == "enabled"
            raise ValueError
    assert os.environ.get("TEST_MODE") is None

def test_restores_value_on_error():
    os.environ["TEST_MODE"] = "disabled"
    with pytest.raises(ValueError):
        with temporary_env("TEST_MODE", "enabled"):
            assert os.environ.get("TEST_MODE") == "enabled"
            raise ValueError
    assert os.environ.get("TEST_MODE") == "disabled"
    os.environ.pop("TEST_MODE")