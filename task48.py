import threading

import pytest


class LockManager:
    def __init__(self, lock, timeout = -1):
        self.lock = lock
        self.timeout = timeout

    def __enter__(self):
        if not self.lock.acquire(timeout = self.timeout):
            raise TimeoutError

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.lock.release()

def test_releases_lock():
    lock = threading.Lock()
    with LockManager(lock):
        assert lock.locked() == True
    assert lock.locked() == False

def test_releases_on_error():
    lock = threading.Lock()
    with pytest.raises(ValueError):
        with LockManager(lock):
            raise ValueError
    assert lock.locked() == False

def test_lock_timeout():
    lock = threading.Lock()
    lock.acquire()
    with pytest.raises(TimeoutError):
        with LockManager(lock, timeout = 1):
            pass
    lock.release()

