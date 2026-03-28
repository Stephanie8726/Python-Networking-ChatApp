import socket
import tkinter as tk
from tkinter import scrolledtext

HOST = '127.0.0.1'
PORT = 65432

# connect to server
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

# GUI setup
root = tk.Tk()
root.title("Python Chat Client")

# display messages
text_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=50, height=20, state='disabled')
text_area.pack(padx=10, pady=10)

# entry for user input
entry = tk.Entry(root, width=40)
entry.pack(side=tk.LEFT, padx=(10,0), pady=(0,10))

def send_message():
    message = entry.get()
    if message:
        client.sendall(message.encode())
        data = client.recv(1024).decode()
        text_area.config(state='normal')
        text_area.insert(tk.END, f"You: {message}\nServer: {data}\n\n")
        text_area.config(state='disabled')
        entry.delete(0, tk.END)
        if message.lower() == "/exit":
            client.close()
            root.quit()

# send button
send_button = tk.Button(root, text="Send", command=send_message)
send_button.pack(side=tk.LEFT, padx=(5,10), pady=(0,10))

root.mainloop()