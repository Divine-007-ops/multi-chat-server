# MultiChatServer

A multiclient chat application developed using Python
socket programming and multithreading.

## Project Description

MultiChatServer is a Python-based chat application
that allows multiple users to communicate through
a central server.

The application supports public messaging,
private messaging, and user management.

## Features

- Multiple client connections
- Public group messaging
- Private messaging between users
- Online users list
- User join and leave notifications
- Unique username validation
- Message timestamps
- Chat history stored in a text file

## Technologies Used

- Python 3
- Socket Programming
- Multithreading
- TCP/IP
- WSL Ubuntu
- Visual Studio Code

## Project Files

- server.py - Handles client connections and messages
- client.py - Connects users to the chat server
- chat_history.txt - Stores public chat messages
- .gitignore - Excludes unnecessary files

## How to Run

### 1. Start the Server

Open a terminal and run:

    python3 server.py

### 2. Start a Client

Open another terminal and run:

    python3 client.py

Enter your username when prompted.

### 3. Connect Multiple Clients

Open additional terminals and run:

    python3 client.py

## Available Commands

/users - Display online users

/msg username message - Send a private message

/quit - Exit the chat

## Example

Public message:

    Divya: Hello everyone!

Private message:

    /msg Bob Hello Bob!

## Author

Divya