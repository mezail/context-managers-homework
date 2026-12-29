import asyncio
from contextlib import asynccontextmanager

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

@asynccontextmanager
async def async_connection():
    connect = AsyncConnection()
    await asyncio.sleep(1)
    connect.connected = True
    try:
        yield connect
    finally:
        await asyncio.sleep(1)
        connect.connected = False

def test_connects(capsys):
    async def main():
        async with async_connection() as connection:
            await connection.send("Hello")
            assert connection.connected == True
        assert connection.connected == False
    asyncio.run(main())
    assert capsys.readouterr().out == "Hello\n"

def test_disconnects_on_error():
    async def main():
        with pytest.raises(ValueError):
            async with async_connection() as connection:
                raise ValueError
        assert connection.connected == False
    asyncio.run(main())
