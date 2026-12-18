import socket

s = socket.create_connection(("34.100.195.217", 5002))
s.settimeout(2)

def receive():
    try:
        while True:
            data = s.recv(4096)
            if not data:
                print("\nConnection closed.")
                return
            print(data.decode(errors="replace"), end="")
    except socket.timeout:
        pass

receive()

while True:
    move = input("\nMove (w/a/s/d): ").strip().lower()
    if move not in ("w", "a", "s", "d"):
        continue

    s.sendall(move.encode() + b"\n")
    receive()