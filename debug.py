import socket
import threading
import time

results = {}
lock = threading.Lock()

def handle_client(cid, conn):
    with conn:
        with lock:
            results[cid] = threading.current_thread() == threading.main_thread()
        time.sleep(1)

def client(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(3)
        s.connect(("127.0.0.1", port))

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.settimeout(3)
    server.bind(("127.0.0.1", 0))
    server.listen(5)
    port = server.getsockname()[1]
    clients, handlers = [], []
    for _ in range(3):
        c = threading.Thread(target=client, args=(port,))
        clients.append(c)
        c.start()
    for cid in range(1, 4):
        conn, addr = server.accept()
        t = threading.Thread(target=handle_client, args=(cid, conn))
        handlers.append(t)
        t.start()
    for t in handlers:
        if t.ident is not None:
            t.join()
    for c in clients: c.join()
    for cid in sorted(results): print(f"Client {cid} on main thread: {results[cid]}")