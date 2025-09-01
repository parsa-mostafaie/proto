import socket

HOST = "192.168.100.8"
PORT = 1390

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    s.connect((HOST, PORT))
    print("Port is open!")
except:
    print("Port is blocked or server not running.")
finally:
    s.close()
