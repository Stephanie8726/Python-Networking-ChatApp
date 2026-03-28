import socket

# server configuration
HOST = '127.0.0.1'  # same as server
PORT = 65432

# create socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# connect to server
client.connect((HOST, PORT))

print("Connected to server. Type /help for commands.")

while True:
    # get user input
    message = input("You: ")

    # send message to server
    client.sendall(message.encode())

    # receive response
    data = client.recv(1024).decode()
    print(f"Server: {data}")

    # exit condition
    if message.lower() == "/exit":
        break

# close connection
client.close()
print("Disconnected from server.")