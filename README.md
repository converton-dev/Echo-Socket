# Echo Socket
A TCP echo server and client in Python. The server sends back whatever the client sends.

## Features
- Only accepts clients from the local network (LAN)
- Disconnects clients that are silent for 10 seconds
- Keeps running when a client times out or disconnects abruptly

## How to Use
Requires [Python 3.10 or newer](https://www.python.org/downloads/).

1. Clone the repo.
2. Find the server computer's IP with `ipconfig` (Windows) or `ip a` (Linux).
3. Set `SERVER_IP` in `echo-client.py` to that IP, and `LAN` in `echo-server.py` to your network's range.
4. Start the server first, or the client can't connect:
   ```
   python echo-server.py
   ```
5. In a second terminal, run the client:
   ```
   python echo-client.py
   ```

## Limitations
- Handles one client at a time
- Traffic isn't encrypted

## What I Learned
- How a TCP client and server connect and exchange data
- The difference between `127.0.0.1`, a LAN address, and `0.0.0.0`
- Why an IP filter isn't enough security by itself
- How I fixed a bug where a client could crash the server: my error handler tried to send a message over a connection that was already dead