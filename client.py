import socket
import threading

HOST = "192.168.100.8"
PORT = 1390


def receive_messages(sock):
    while True:
        try:
            data = sock.recv(4096)
            if not data:
                break
            print("\n" + data.decode())
        except:
            break


def start_client():
    username = input("Enter your username: ")
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((HOST, PORT))
    s.sendall(username.encode())

    threading.Thread(target=receive_messages, args=(s,), daemon=True).start()

    while True:
        to = input("> Send to: ")
        msg = input("> Message: ")
        s.sendall(f"{to}:{msg}".encode())


if __name__ == "__main__":
    start_client()
