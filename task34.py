import pytest


class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.file.close()

def test_closes_file():
    with FileManager("test.txt", "w") as file:
        file.write("Hello")
    assert file.closed

def test_closes_on_error():
    with pytest.raises(ValueError):
        with FileManager("test.txt", "w") as file:
            file.write("Hello")
            raise ValueError
    assert file.closed