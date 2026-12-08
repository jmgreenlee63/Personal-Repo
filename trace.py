conn, addr = server_sock.accept()
with conn:
    data = conn.recv(1024)
    print(data)
