import asyncio

import pytest


class AsyncConnection:
    def __init__(self):
        self.connected = False
    async def __aenter__(self):
        self.connected = True
        return self
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        self.connected = False
    async def send(self, data):
        if self.connected:
            await asyncio.sleep(1)
            print(data)
        else:
            raise RuntimeError

def test_sends_data(capsys):
    async def main():
        async with AsyncConnection() as connection:
            assert connection.connected == True
            await connection.send("Hello")
        assert connection.connected == False
    asyncio.run(main())
    assert capsys.readouterr().out == "Hello\n"

def test_send_disconnected():
    with pytest.raises(RuntimeError):
        asyncio.run(AsyncConnection().send("Hello"))

def test_disconnects_on_error():
    async def main():
        with pytest.raises(ValueError):
            async with AsyncConnection() as connection:
                assert connection.connected == True
                raise ValueError
        assert connection.connected == False
    asyncio.run(main())



