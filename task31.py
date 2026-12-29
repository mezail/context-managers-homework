class SimpleContext:
    def __enter__(self):
        print("Entering context")

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Exiting context")

def test_simple_context_enter_and_exit_on_success(capsys):
    with SimpleContext():
        print("Inside")
    assert capsys.readouterr().out == "Entering context\nInside\nExiting context\n"

def test_simple_context_prints_exit_with_exception(capsys):
    try:
        with SimpleContext():
            raise ValueError
    except ValueError:
        print("Caught")
    assert capsys.readouterr().out == "Entering context\nExiting context\nCaught\n"


