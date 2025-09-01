import socket
import threading

HOST = "192.168.100.8"
PORT = 1390

clients = {}  # key: username, value: conn


def handle_client(conn, addr):
    print(f"New connection: {addr}")
    username = conn.recv(1024).decode()
    clients[username] = conn
    print(f"{username} joined chat.")

    while True:
        try:
            data = conn.recv(4096)
            if not data:
                break
            message = data.decode()
            to_user, msg = message.split(":", 1)
            if to_user in clients:
                clients[to_user].sendall(f"{username}: {msg}".encode())
        except:
            break

    print(f"{username} disconnected.")
    del clients[username]
    conn.close()


def start_server():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind((HOST, PORT))
    s.listen()
    print(f"Server listening on {HOST}:{PORT}")
    while True:
        conn, addr = s.accept()
        threading.Thread(target=handle_client, args=(conn, addr)).start()


if __name__ == "__main__":
    start_server()
