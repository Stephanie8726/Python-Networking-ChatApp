# Overview

## Python Networking Chat Application
This project is a simple client-server application built using Python. It demonstrates how two programs communicate over a network using TCP sockets.

The client sends requests to the server, and the server processes those requests and returns responses. The project has been enhanced with:

- A **Graphical User Interface (GUI)** using Tkinter for better user interaction  
- A **local SQLite database** that allows the server to retrieve stored information based on client requests  

The application supports multiple commands and demonstrates networking concepts such as sockets, ports, and communication protocols in practice.


[Software Demo Video](https://youtu.be/m41Impf2wC8)


# Features - the program supports the following commands:
### 🔹 Basic Commands
- `/help` – Displays available commands  
- `/time` – Returns the current server time  
- `/echo <message>` – Sends back the same message  
- `/exit` – Closes the connection  

### 🔹 Database Commands
- `/getinfo <id>` – Retrieves information from the database using an ID  
- `/getinfo name <keyword>` – Searches the database by name keyword  


# How It Works
- The server listens for incoming connections  
- The client connects to the server using an IP address and port  
- The client sends requests through the GUI interface  
- The server processes the request  
- The server retrieves data from a local SQLite database (if needed)  
- The server sends a response back to the client  
- The client displays the response in the GUI  


# Development Environment
- Python  
- Socket Library (built-in)  
- Tkinter (for GUI)  
- SQLite3 (for database)  
- VS Code  
- Windows Terminal  


# Setup Instructions
1. Run the database setup script (only once):