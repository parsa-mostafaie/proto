import socket
import threading

HOST = "0.0.0.0"
PORT = 1390

clients = {}  # username -> socket


def handle_client(conn, addr):
    try:
        while True:
            data = conn.recv(4096).decode().strip()
            if not data:
                break

            if data.startswith("parsa://+"):
                username = data.split("+", 1)[1]
                if username in clients:
                    conn.sendall(b"error: username taken\n")
                else:
                    clients[username] = conn
                    conn.sendall(b"ok: registered\n")
                    print(f"[+] {username} registered from {addr}")

            elif data.startswith("parsa://@"):
                try:
                    rest = data.split("@", 1)[1]  # @NAME$TEXT -> NAME$TEXT
                    to, msg = rest.split("$")
                except Exception:
                    conn.sendall(b"error: bad format\n")
                    continue

                if to in clients:
                    try:
                        clients[to].sendall(
                            f"msg from @{username}: {msg}\n".encode())
                        conn.sendall(b"ok: delivered\n")
                    except Exception:
                        conn.sendall(b"error: delivery failed\n")
                else:
                    conn.sendall(b"error: user not found\n")
            else:
                conn.sendall(b"error: unknown command\n")
    except ConnectionResetError:
        print(f"[-] {username} forcibly disconnected")
    except Exception as e:
        print("[ERROR] Send error:", e)
    finally:
        for u, c in list(clients.items()):
            if c == conn:
                del clients[u]
                print(f"[-] {u} disconnected")
        conn.close()


def start():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind((HOST, PORT))
    s.listen()
    print(f"[SERVER] Listening on {HOST}:{PORT}")
    while True:
        conn, addr = s.accept()
        threading.Thread(target=handle_client, args=(
            conn, addr), daemon=True).start()


if __name__ == "__main__":
    start()
