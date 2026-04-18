import pytest
import asyncio
import websockets
import json
import logging
from ..server.server import start_server, connected_clients
from ..utils.logger import get_logger

# Disable logging for tests to make output cleaner
get_logger("Server").setLevel(logging.CRITICAL)

@pytest.fixture
def anyio_backend():
    return 'asyncio'

@pytest.mark.asyncio
async def test_server_connection():
    server_task = asyncio.create_task(start_server("127.0.0.1", 8001))
    await asyncio.sleep(0.1)  # Let server start
    
    uri = "ws://127.0.0.1:8001"
    async with websockets.connect(uri) as websocket:
        # Check if connected clients set increased
        assert len(connected_clients) == 1
        
        # Send a message
        await websocket.send("Test message")
        
        # We should receive broadcast about client joining
        join_msg = await websocket.recv()
        data = json.loads(join_msg)
        assert "Client joined:" in data["message"]
        
        # We should receive our own message back
        msg = await websocket.recv()
        data = json.loads(msg)
        assert "Test message" in data["message"]
        
    # After connection context closes, client should be removed
    await asyncio.sleep(0.1) # Let disconnect handler process
    assert len(connected_clients) == 0
    server_task.cancel()
