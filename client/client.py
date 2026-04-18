import asyncio
import websockets
import json
import uuid
from aioconsole import ainput
from colorama import Fore, Style
from utils.logger import get_logger

logger = get_logger("Client")

async def receive_messages(websocket):
    """Continuously receive and display messages from the server."""
    try:
        async for message_content in websocket:
            try:
                data = json.loads(message_content)
                timestamp = data.get("timestamp", "")
                message = data.get("message", "")
                
                # Format output slightly to distinguish from user input
                print(f"\r{Fore.CYAN}[{timestamp}] {Fore.YELLOW}{message}{Style.RESET_ALL}")
                # Print prompt again
                print(f"{Fore.GREEN}You > {Style.RESET_ALL}", end="", flush=True)
            except json.JSONDecodeError:
                print(f"\r{Fore.CYAN}[Server Broadcast]{Style.RESET_ALL} {message_content}")
                print(f"{Fore.GREEN}You > {Style.RESET_ALL}", end="", flush=True)
                
    except websockets.exceptions.ConnectionClosed:
        print(f"\n{Fore.RED}Disconnected from server.{Style.RESET_ALL}")
    except Exception as e:
        logger.error(f"Error receiving message: {e}")

async def send_messages(websocket):
    """Continuously read user input and send to the server."""
    try:
        while True:
            # Use aioconsole for async non-blocking input
            message = await ainput(f"{Fore.GREEN}You > {Style.RESET_ALL}")
            if message.strip():
                if message.strip().lower() in ['exit', 'quit']:
                    print(f"{Fore.YELLOW}Disconnecting...{Style.RESET_ALL}")
                    break
                await websocket.send(message)
    except asyncio.CancelledError:
        pass
    except Exception as e:
        logger.error(f"Error sending message: {e}")

async def start_client(host="127.0.0.1", port=8000, username=None):
    """Starts the WebSocket client and connects to the server."""
    uri = f"ws://{host}:{port}"
    if not username:
        username = f"user_{uuid.uuid4().hex[:6]}"
        
    logger.info(f"Connecting to {uri} as {username}...")
    
    try:
        async with websockets.connect(uri) as websocket:
            logger.info("Connected successfully! Type 'exit' to quit.")
            
            # Announce username
            await websocket.send(f"[Hello, I am {username}]")
            
            # Create tasks for sending and receiving concurrently
            receive_task = asyncio.create_task(receive_messages(websocket))
            send_task = asyncio.create_task(send_messages(websocket))
            
            # Wait for either task to finish (e.g. if send_task breaks on 'exit')
            done, pending = await asyncio.wait(
                [receive_task, send_task],
                return_when=asyncio.FIRST_COMPLETED
            )
            
            # Cancel pending tasks
            for task in pending:
                task.cancel()
                
    except websockets.exceptions.ConnectionRefusedError:
        logger.error(f"Connection refused. Make sure the server is running at {uri}")
    except Exception as e:
        logger.error(f"Client error: {e}")

def run(host="127.0.0.1", port=8000, username=None):
    """Synchronous wrapper to run the client."""
    try:
        asyncio.run(start_client(host, port, username))
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Client stopped gracefully.{Style.RESET_ALL}")
