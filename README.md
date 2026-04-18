# CLI-based WebSocket Broadcast System
The referance of this poject is taken from [Roadmap.sh](https://roadmap.sh/projects/broadcast-server)
A real-time communication system using WebSockets . Clients can connect via CLI to broadcast messages to all connected participants. Built purely with Python.

## Features

- **Real-time Broadcasting:** Messages sent from one client are instantly broadcast to all others.
- **Concurrent Connections:** Handles multiple clients simultaneously safely.
- **Client Identifiers:** Optionally specify a username, or get an auto-generated one.
- **Colored Terminal Output:** Intuitive UI using `colorama`.
- **Virtual Environment:**For the dependency management.
- **Graceful Shutdown:** Handles CTRL+C gracefully for both client and server limits.

## Tech Stack

- **Python 3.11+**
- **websockets** for pure asynchronous ws communication
- **aioconsole** for non-blocking asynchronous CLI input
- **Virtual Environment**

## Installation

### Local Installation

1. Create and activate a Virtual Environment (Recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies & CLI tool:
   ```bash
   pip install -e .
   ```
   *This will make the `broadcast-server` command available globally in your environment.*

### Docker Installation

You can run the entire system via Docker Compose:

```bash
docker-compose up --build
```
This will start the WebSocket server on port 8000.

## Usage Guide

Once installed (`pip install -e .`), you can access both the server and client functionalities through the single CLI tool.

### Start the Server

```bash
# Starts the server on default host (0.0.0.0) and port (8000)
broadcast-server start

# Or specify custom host/port:
broadcast-server start --host 127.0.0.1 --port 9000
```

### Connect a Client

Open a new terminal (or several) and connect to the server:

```bash
# Connects to default localhost:8000
broadcast-server connect

# Connect with a custom username:
broadcast-server connect --username Alice

# Connect to a specific host:
broadcast-server connect --host 192.168.1.100 --port 9000
```

### Flow Example

1. Run `broadcast-server start`
2. Open Terminal A: `broadcast-server connect --username Alice`
3. Open Terminal B: `broadcast-server connect --username Bob`
4. Type in Alice's terminal: `Hello everyone!`
5. Bob's terminal will display `[Timestamp] [127.0.0.1:port] Hello everyone!`

## Future Improvements

- Add direct peer-to-peer private messaging.
- Rooms/Channels support (e.g., `#general`, `#random`).
- JWT Authentication for clients.
- SSL/WSS support for secure production deployment.
- Admin can also send messages to all the clients.