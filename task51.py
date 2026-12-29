import pytest


class ReentrantContext:
    def __init__(self):
        self.depth = 0
    def __enter__(self):
        self.depth += 1
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.depth > 0:
            self.depth -= 1

def test_nested_depth(capsys):
    context = ReentrantContext()
    with context:
        print(context.depth)
        with context:
            print(context.depth)
        print(context.depth)
    print(context.depth)
    assert capsys.readouterr().out == '1\n2\n1\n0\n'

def test_restores_on_error(capsys):
    context = ReentrantContext()
    with context:
        print(context.depth)
        with pytest.raises(ValueError):
            with context:
                print(context.depth)
                raise ValueError
        print(context.depth)
    print(context.depth)
    assert capsys.readouterr().out == '1\n2\n1\n0\n'