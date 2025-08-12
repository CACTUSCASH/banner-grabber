# Banner Grabber

A simple TCP banner grabbing tool written in Python. It connects to a specified host and port, reads the response, and prints the service banner. Banner grabbing can help identify running services and versions for reconnaissance and troubleshooting.

## Features

- Connects to any TCP port and attempts to read the service banner
- Configurable timeout
- Command‑line interface—specify host and port via arguments
- Gracefully handles errors and provides informative messages

## Usage

```
bash
python3 banner_grabber.py <host> <port>

# Example
python3 banner_grabber.py example.com 80
```

Use responsibly and only on systems you own or have explicit permission to test.

## Learning Objectives

This project demonstrates basic socket programming, network service interaction, and defensive considerations for reducing information leakage in service banners.
