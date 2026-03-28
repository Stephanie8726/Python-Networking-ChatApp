import socket
import sqlite3
from datetime import datetime

HOST = '127.0.0.1'
PORT = 65432

# create socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()
print("Server is running and waiting for connection...")

conn, addr = server.accept()
print(f"Connected by {addr}")

# database connection
db_conn = sqlite3.connect("data.db")
cursor = db_conn.cursor()

while True:
    data = conn.recv(1024).decode()
    if not data:
        break

    print(f"Client says: {data}")

    if data.lower() == "/time":
        response = f"Server Time: {datetime.now()}"

    elif data.lower() == "/help":
        response = "Commands: /time, /help, /echo <message>, /exit, /getinfo <id>, /getinfo name <keyword>"

    elif data.lower().startswith("/echo"):
        response = data[6:]

    elif data.lower().startswith("/getinfo"):
        try:
            parts = data.split(maxsplit=2)
            if len(parts) == 2:
                # by ID
                _, id_str = parts
                cursor.execute("SELECT name, description FROM info WHERE id=?", (int(id_str),))
                row = cursor.fetchone()
                response = f"{row[0]}: {row[1]}" if row else "No data found for that ID."
            elif len(parts) == 3 and parts[1].lower() == "name":
                # by keyword in name
                _, _, keyword = parts
                cursor.execute("SELECT name, description FROM info WHERE name LIKE ?", ('%'+keyword+'%',))
                rows = cursor.fetchall()
                if rows:
                    response = "\n".join([f"{r[0]}: {r[1]}" for r in rows])
                else:
                    response = "No data found matching that name."
            else:
                response = "Usage: /getinfo <id> OR /getinfo name <keyword>"
        except Exception as e:
            response = "Error processing request. Usage: /getinfo <id> OR /getinfo name <keyword>"

    elif data.lower() == "/exit":
        response = "Goodbye!"
        conn.sendall(response.encode())
        break

    else:
        response = "Unknown command. Type /help"

    conn.sendall(response.encode())

conn.close()
server.close()
db_conn.close()
print("Server closed.")