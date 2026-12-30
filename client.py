import socket
import threading

HOST = "127.0.0.1"
PORT = 5555

username = input("Enter your username: ").strip()



client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect((HOST, PORT))
except OSError as error:
    print(f"Connection failed: {error}")
    raise SystemExit(1)

# Send username to server
client.sendall(username.encode())
response = client.recv(1024).decode().strip()

if response == "USERNAME_TAKEN":
    print("Username already taken! Choose another username.")
    client.close()
    raise SystemExit(1)

elif response == "INVALID_USERNAME":
    print("Invalid username! Please enter a valid name.")
    client.close()
    raise SystemExit(1)

elif response != "USERNAME_ACCEPTED":
    print("Unexpected server response.")
    client.close()
    raise SystemExit(1)

print("Connected to chat server!")
print("Commands:")
print("/users - Show online users")
print("/msg username message - Private message")
print("/quit - Exit chat")


def receive():
    while True:
        try:
            data = client.recv(1024)

            if not data:
                print("\nServer disconnected.")
                break

            print(data.decode(), end="")

        except (OSError, UnicodeDecodeError):
            break


def write():
    while True:
        try:
            message = input()

            if message.lower() == "/quit":
                break

            if message.strip():
                client.sendall(message.encode())

        except (OSError, EOFError):
            break

    try:
        client.shutdown(socket.SHUT_RDWR)
    except OSError:
        pass

    client.close()


receive_thread = threading.Thread(
    target=receive,
    daemon=True
)

receive_thread.start()

write()