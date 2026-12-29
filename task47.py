import pytest


class Transaction:
    def __init__(self, database):
        self.database = database

    def __enter__(self):
        self.db_copy = self.database.copy()
        return self.db_copy
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            self.database.clear()
            for k,v in self.db_copy.items():
                self.database[k] = v

def test_commits():
    database = {"balance": 100}
    with Transaction(database) as data:
        data["rubles"] = 10
        data["balance"] += 40
        assert database == {"balance": 100}
    assert database == {"balance": 140, "rubles": 10}

def test_delete_keys():
    database = {"balance": 100}
    with Transaction(database) as data:
        data.clear()
        data["rubles"] = 10
        assert database == {"balance": 100}
    assert database == {"rubles": 10}

def test_rolls_back():
    database = {"balance": 100}
    with pytest.raises(ValueError):
        with Transaction(database) as data:
            data["balance"] += 40
            raise ValueError
    assert database == {"balance": 100}

