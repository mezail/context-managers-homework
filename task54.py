from contextlib import AsyncExitStack
import asyncio
from unittest.mock import patch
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

class MultiConnectionManager:
    def __init__(self, loop):
        self.loop = loop
        self.astack = AsyncExitStack()

    async def __aenter__(self):
        try:
            self.connections = []
            for _ in range(self.loop):
                a = await  self.astack.enter_async_context(AsyncConnection())
                self.connections.append(a)
            return self.connections
        except Exception:
            await self.astack.aclose()
            raise

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.astack.aclose()

def test_closes_connections():
    async def main():
        async with MultiConnectionManager(4) as connections:
            assert len(connections) == 4
            for connection in connections:
                assert connection.connected == True
        for connection in connections:
            assert connection.connected == False
    asyncio.run(main())

def test_closes_on_connect_error():
    async def main():
        manager = MultiConnectionManager(2)
        async def fake_enter(connection):
            if manager.connections == []:
                connection.connected = True
                return connection
            else:
                raise RuntimeError
        with pytest.raises(RuntimeError):
            with patch.object(AsyncConnection, "__aenter__", new =fake_enter):
                async with manager:
                    pass
        assert manager.connections[0].connected == False
    asyncio.run(main())
