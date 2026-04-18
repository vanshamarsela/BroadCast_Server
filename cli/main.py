import argparse
from server.server import run as run_server
from client.client import run as run_client

def main():
    parser = argparse.ArgumentParser(description="CLI-based WebSocket Broadcast System")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Start server command
    server_parser = subparsers.add_parser("start", help="Starts the WebSocket server")
    server_parser.add_argument("--host", type=str, help="Host to bind the server to")
    server_parser.add_argument("--port", type=int, help="Port to bind the server to")
    
    # Connect client command
    client_parser = subparsers.add_parser("connect", help="Connects to the WebSocket server")
    client_parser.add_argument("--host", type=str, default="127.0.0.1", help="Server host to connect to")
    client_parser.add_argument("--port", type=int, default=8000, help="Server port to connect to")
    client_parser.add_argument("--username", type=str, help="Your username for the chat")

    args = parser.parse_args()

    if args.command == "start":
        run_server(host=args.host, port=args.port)
    elif args.command == "connect":
        run_client(host=args.host, port=args.port, username=args.username)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
