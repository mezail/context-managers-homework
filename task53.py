import tempfile
import os
import pathlib
from contextlib import ExitStack, contextmanager
import time
from unittest.mock import patch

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

class TestEnvironment:
    __test__ = False
    def __init__(self):
        self.stack = ExitStack()
    def __enter__(self):
        try:
            tmpf = tempfile.TemporaryDirectory()
            self.tmpdir = self.stack.enter_context(tmpf)
            self.path = pathlib.Path(self.tmpdir) / 'test.txt'
            self.path.write_text('hello')
            self.stack.enter_context(temporary_env("APP_MODE", "test"))
            self.start = time.perf_counter()
        except Exception:
            self.stack.close()
            raise

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.result = time.perf_counter() - self.start
        self.stack.close()

def test_cleans_up():
    env = TestEnvironment()
    old_value = os.environ.get("APP_MODE")
    with env:
        assert env.path.read_text() == 'hello'
        assert os.environ.get("APP_MODE") == "test"
    assert os.environ.get("APP_MODE") == old_value
    assert os.path.exists(env.tmpdir) == False
    assert env.result > 0

def test_cleans_on_error():
    env = TestEnvironment()
    old_value = os.environ.get("APP_MODE")
    with pytest.raises(ValueError):
        with env:
            raise ValueError
    assert os.environ.get("APP_MODE") == old_value
    assert os.path.exists(env.tmpdir) == False
    assert env.result > 0

def test_cleans_on_setup_error():
    env = TestEnvironment()
    old_value = os.environ.get("APP_MODE")
    with pytest.raises(OSError):
        with patch("pathlib.Path.write_text", side_effect=OSError):
            with env:
                pass
    assert os.environ.get("APP_MODE") == old_value
    assert os.path.exists(env.tmpdir) == False
