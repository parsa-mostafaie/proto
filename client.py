import socket
import threading
import argparse


SERVER = "192.168.100.8"
PORT = 1390


def listen(sock):
  while True:
    try:
      data = sock.recv(4096)
      if not data:
        break
      print("\n[RECV]", data.decode().strip())
    except:
      break


def main():
  username = input("Enter username: ").strip()
  sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
  sock.connect((SERVER, PORT))

  # Register
  sock.sendall(f"parsa://+{username}".encode())
  resp = sock.recv(4096).decode().strip()
  print("[SERVER]", resp)
  if not resp.startswith("ok:"):
    return

  threading.Thread(target=listen, args=(sock,), daemon=True).start()

  while True:
    to = input("> Send to: ").strip()
    msg = input("> Message: ").strip()
    proto = f"parsa://@{to}${msg}"
    sock.sendall(proto.encode())


if __name__ == "__main__":
  parser = argparse.ArgumentParser("python client.py")
  parser.add_argument(
      "--server", help="IP of parsa-proto-compatible server that listens on port 1390 (Default: 127.0.0.1)", type=str, default="127.0.0.1")
  args = parser.parse_args()
  SERVER = args.server
  main()
