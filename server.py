import socket
import threading
from datetime import datetime
from pathlib import Path

HOST = "127.0.0.1"
PORT = 5555
HISTORY_FILE = Path(__file__).resolve().parent / "chat_history.txt"
history_lock = threading.Lock()

clients = {}
lock = threading.Lock()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen()

print("Server started successfully!")
print("Waiting for clients...")

def get_timestamp():
    return datetime.now().strftime("%H:%M:%S")

def save_chat_history(message):
    try:
        with history_lock:
            with open(HISTORY_FILE, "a", encoding="utf-8") as file:
                file.write(message + "\n")

    except OSError as error:
        print(f"Could not save chat history: {error}")    


def send_message(client, message):
    try:
        client.sendall((message + "\n").encode())
    except OSError:
        pass


def broadcast(message):
    with lock:
        connected_clients = list(clients.keys())

    for client in connected_clients:
        send_message(client, message)


def show_online_users(client):
    with lock:
        usernames = list(clients.values())

    message = "\n===== ONLINE USERS =====\n"

    for index, username in enumerate(usernames, start=1):
        message += f"{index}. {username}\n"

    message += f"Total online: {len(usernames)}\n"
    message += "========================"

    send_message(client, message)


def private_message(sender, recipient, message):
    with lock:
        target_client = None

        for client, username in clients.items():
            if username == recipient:
                target_client = client
                break

    if target_client is None:
        return False

    timestamp = get_timestamp()

    send_message(
        target_client,
        f"[{timestamp}] [Private from {sender}]: {message}"
    )

    return True


def handle_client(client):
    try:
        data = client.recv(1024)

        if not data:
            return

        username = data.decode().strip()

        with lock:
            existing_users = list(clients.values())

            if username in existing_users:
                client.sendall(b"USERNAME_TAKEN\n")
                return

            if not username:
                client.sendall(b"INVALID_USERNAME\n")
                return

            clients[client] = username

        client.sendall(b"USERNAME_ACCEPTED\n")

        print(f"{username} connected!")
        broadcast(f"{username} joined the chat!")

        while True:
            data = client.recv(1024)

            if not data:
                break

            message = data.decode().strip()

            if message == "/users":
                show_online_users(client)

            elif message.startswith("/msg "):
                parts = message.split(" ", 2)

                if len(parts) < 3 or not parts[2].strip():
                    send_message(
                        client,
                        "Usage: /msg username message"
                    )
                    continue

                recipient = parts[1]
                private_text = parts[2]

                success = private_message(
                    username,
                    recipient,
                    private_text
                )

                if success:
                    timestamp = get_timestamp()

                    send_message(
                        client,
                        f"[{timestamp}] [Private to {recipient}]: {private_text}"
                    )
                else:
                    send_message(
                        client,
                        f"User '{recipient}' is not online."
                    )

            elif message:
                timestamp = get_timestamp()

                formatted_message = (
                    f"[{timestamp}] {username}: {message}"
                )

                print(formatted_message)
                save_chat_history(formatted_message)
                broadcast(formatted_message)

    except(OSError, UnicodeDecodeError):
        pass

    finally:
        with lock:
            username = clients.pop(client, None)

        client.close()

        if username is not None:
            print(f"{username} disconnected!")
            broadcast(f"{username} left the chat!")


def receive():
    while True:
        client, address = server.accept()

        print(f"Connection from {address}")

        thread = threading.Thread(
            target=handle_client,
            args=(client,),
            daemon=True
        )

        thread.start()


receive()