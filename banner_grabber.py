#!/usr/bin/env python3
"""
Simple banner grabber using sockets.

Usage:
    python3 banner_grabber.py <host> <port>

Example:
    python3 banner_grabber.py example.com 80

This tool connects to a TCP service and attempts to read the service banner.
Use responsibly and only on systems you own or have permission to test.
"""

import socket
import sys


def grab_banner(host: str, port: int, timeout: float = 5.0) -> str:
    """Attempt to connect to host:port and return the received banner string."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            sock.connect((host, port))
            banner = sock.recv(1024)
            return banner.decode(errors="ignore")
    except Exception as exc:
        return f"Error: {exc}"


def main() -> None:
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <host> <port>")
        sys.exit(1)
    host = sys.argv[1]
    try:
        port = int(sys.argv[2])
    except ValueError:
        print("Port must be an integer.")
        sys.exit(1)
    result = grab_banner(host, port)
    print(result)


if __name__ == "__main__":
    main()
