import socket

host = "127.0.0.1"
port = 8080

try:
    connection = socket.create_connection(
        (host, port), timeout=3
    )
    connection.close()
    print("Port is accessible")
except OSError:
    print("Port is not accessible")