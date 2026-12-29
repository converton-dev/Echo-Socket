import socket

SERVER_IP = "192.168.4.97" # Can't use 127.0.0.1 because server's LAN check expects an IP from LAN not this computer
PORT = 65432

# Open a socket and automatically close it
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s: # AF_INET is the address family for IPv4
    s.connect((SERVER_IP, PORT))
    s.sendall(b"Hello, World")
    data = s.recv(1024)

print(f"Received {data!r}")