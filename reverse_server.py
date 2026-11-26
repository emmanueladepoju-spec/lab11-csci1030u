
import socket

HOST, PORT = "127.0.0.1", 50011


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    print(f"Listening on {HOST}:{PORT} (Ctrl-C to stop)")

    while True:
        conn, addr = server.accept()
        with conn:
            data = conn.recv(1024)
            if not data:
                continue

            message = data.decode()
            reversed_message = message[::-1]
            conn.sendall(reversed_message.encode())


if __name__ == "__main__":
    main()
