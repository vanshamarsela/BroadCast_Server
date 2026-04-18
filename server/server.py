import asyncio
import websockets
import json
import os
from datetime import datetime
import aioconsole
from utils.logger import get_logger

logger = get_logger("Server")

# Maintain a set of connected websocket clients
connected_clients = set()

async def broadcast_message(message: str, sender_ws=None):
    """
    Broadcasts a message to all connected clients.
    If sender_ws is provided, the message is not sent back to the sender.
    """
    if connected_clients:
        # Create a formatted message with timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        message_data = json.dumps({
            "timestamp": timestamp,
            "message": message
        })
        
        # Send to all clients
        await asyncio.gather(
            *[client.send(message_data) for client in connected_clients]
        )

async def handle_client(websocket):
    """Handles an individual client connection."""
    client_address = f"{websocket.remote_address[0]}:{websocket.remote_address[1]}"
    logger.info(f"New client connected: {client_address}")
    
    # Add client to the connected set
    connected_clients.add(websocket)
    
    # Notify others about the new connection
    await broadcast_message(f"Client joined: {client_address}")
    
    try:
        async for message in websocket:
            logger.info(f"Received from {client_address}: {message}")
            # Broadcast the received message
            await broadcast_message(f"[{client_address}] {message}")
            
    except websockets.exceptions.ConnectionClosed as e:
        logger.warning(f"Client connection closed: {client_address}")
    except Exception as e:
        logger.error(f"Error handling client {client_address}: {e}")
    finally:
        # Remove client on disconnect
        connected_clients.remove(websocket)
        logger.info(f"Client disconnected: {client_address}")
        # Notify others about the disconnection
        await broadcast_message(f"Client left: {client_address}")

async def server_input_task():
    """Reads input from the server console and broadcasts it."""
    while True:
        try:
            message = await aioconsole.ainput()
            if message:
                logger.info(f"Server Admin: {message}")
                await broadcast_message(f"[SERVER ADMIN] {message}")
        except asyncio.CancelledError:
            break
        except Exception as e:
            logger.error(f"Server input error: {e}")

async def start_server(host="0.0.0.0", port=8000):
    """Starts the WebSocket server."""
    logger.info(f"Starting broadcast server on ws://{host}:{port}")
    try:
        input_task = asyncio.create_task(server_input_task())
        async with websockets.serve(handle_client, host, port):
            # Run forever
            await asyncio.Future()  
    except asyncio.CancelledError:
        pass
    except Exception as e:
        logger.error(f"Server error: {e}")
    finally:
        if 'input_task' in locals():
            input_task.cancel()

def run(host=None, port=None):
    """Synchronous wrapper to run the server."""
    from dotenv import load_dotenv
    load_dotenv()
    
    host = host or os.getenv("WS_HOST", "0.0.0.0")
    port = int(port or os.getenv("WS_PORT", "8000"))
    
    try:
        asyncio.run(start_server(host, port))
    except KeyboardInterrupt:
        logger.info("Server stopped gracefully via KeyboardInterrupt (CTRL+C)")
