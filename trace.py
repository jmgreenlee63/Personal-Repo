import socket
import threading


def recv_exact(conn, n):
    data = b''
    while len(data) < n:
        chunk = conn.recv(n - len(data))
        if not chunk:
            raise EOFError('Connection closed early')
        data += chunk
    return data


def client(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(3)
        s.connect(('127.0.0.1', port))
        s.sendall(b'HELLO')
        s.sendall(b'WORLD')


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.settimeout(3)
    server.bind(('127.0.0.1', 0))
    server.listen(1)
    port = server.getsockname()[1]
    worker = threading.Thread(target=client, args=(port,))
    worker.start()
    conn, addr = server.accept()
    with conn:
        conn.settimeout(3)
        print(recv_exact(conn, 3))
        print(recv_exact(conn, 4))
        print(recv_exact(conn, 3))
    worker.join()
