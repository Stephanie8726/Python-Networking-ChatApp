import socket
from datetime import datetime

# server configuration
HOST = '127.0.0.1'  # localhost
PORT = 65432        # port number

# create socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# bind socket to address and port
server.bind((HOST, PORT))

# listen for incoming connections
server.listen()

print("Server is running and waiting for connection...")

# accept client connection
conn, addr = server.accept()
print(f"Connected by {addr}")

while True:
    # receive data from client
    data = conn.recv(1024).decode()

    if not data:
        break

    print(f"Client says: {data}")

    # handle commands
    if data.lower() == "/time":
        response = f"Server Time: {datetime.now()}"
    
    elif data.lower() == "/help":
        response = "Commands: /time, /help, /echo <message>, /exit"
    
    elif data.lower().startswith("/echo"):
        response = data[6:]  # get message after /echo
    
    elif data.lower() == "/exit":
        response = "Goodbye!"
        conn.sendall(response.encode())
        break
    
    else:
        response = "Unknown command. Type /help"

    # send response back to client
    conn.sendall(response.encode())

# close connection
conn.close()
server.close()
print("Server closed.")