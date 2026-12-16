import os
import socket
import struct


HOST = "0.0.0.0"
PORT = 5001
SAVE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "received_files")

os.makedirs(SAVE_DIR, exist_ok=True)


def receive_exact(conn: socket.socket, size: int) -> bytes:
    """Receive exactly size bytes or raise an error if the connection ends."""
    data = bytearray()
    while len(data) < size:
        chunk = conn.recv(min(4096, size - len(data)))
        if not chunk:
            raise ConnectionError("Client disconnected before transfer completed")
        data.extend(chunk)
    return bytes(data)


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(5)

        print(f"TCP File Server listening on port {PORT}...")

        try:
            while True:
                conn, address = server.accept()
                print("Connected by:", address)

                with conn:
                    try:
                        name_length = struct.unpack("!H", receive_exact(conn, 2))[0]
                        if name_length == 0:
                            raise ValueError("Invalid filename")

                        filename = receive_exact(conn, name_length).decode("utf-8")
                        filename = os.path.basename(filename.replace("\\", "/"))
                        if filename in ("", ".", ".."):
                            raise ValueError("Invalid filename")

                        file_size = struct.unpack("!Q", receive_exact(conn, 8))[0]
                        save_path = os.path.join(SAVE_DIR, filename)
                        remaining = file_size

                        with open(save_path, "wb") as file:
                            while remaining > 0:
                                chunk = conn.recv(min(4096, remaining))
                                if not chunk:
                                    raise ConnectionError("Incomplete file received")
                                file.write(chunk)
                                remaining -= len(chunk)

                        print(f"Received {filename} ({file_size} bytes)")
                        conn.sendall(b"File received successfully")
                    except (ConnectionError, OSError, UnicodeDecodeError, ValueError) as error:
                        print("Transfer error:", error)
        except KeyboardInterrupt:
            print("\nServer stopped.")


if __name__ == "__main__":
    main()
