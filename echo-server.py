import socket
import ipaddress

HOST = "0.0.0.0" # <- Server Address (0.0.0.0 means accept any connection no matter server address)
PORT = 65432
LAN = ipaddress.ip_network("192.168.4.0/22")

# Open a socket and automatically close it
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s: # AF_INET is the address family for IPv4
    # Link the Host and Port together "Accept connections on server ip"
    s.bind((HOST, PORT)) # Since we are using IPv4 we supply params as a two-tuple

    # Listen for a signal
    s.listen()

    # Get the connection, ip, and port of the client
    while True:
        clientConnection, (clientIP, clientPort) = s.accept()
        
        # Open the connection and automatically close it
        with clientConnection:
            clientConnection.settimeout(10)
            print(f"IP Address Connected: {clientIP}")

            try:
                # Check if the client IP is in local network
                if (ipaddress.ip_address(clientIP) not in LAN):
                    clientConnection.recv(1024) # Read to prevent WinError 10054
                    print(f"Rejected IP {clientIP}. Reason -> Not in Local Network of server.")
                    clientConnection.sendall(f"Your current IP ({clientIP}) is not a member of the server's LAN.".encode())
                else:
                    # Echos the data into 1024 byte long chunks. Keep going forever until we have gone through all the data.
                    while True:
                        data = clientConnection.recv(1024)
                        if not data:
                            break
                        clientConnection.sendall(data)
            except TimeoutError:
                print(f"Connection Lost with IP {clientIP}. Reason -> Connection has timed out")
                # Return the error message to the client unless the client disconnected early
                try: clientConnection.sendall(f"Your current IP ({clientIP}) has timed out.".encode())
                except OSError: pass
            except ConnectionError as e:
                print(f"Connection Lost with IP {clientIP}. Reason -> {e}")