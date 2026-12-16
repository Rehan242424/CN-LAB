import os
import socket
import struct


SERVER_HOST = "127.0.0.1"  # Change to the server computer's IPv4 address.
SERVER_PORT = 5001


def main() -> None:
    file_path = input("Enter the full path of the file to send: ").strip().strip('"')
    if not os.path.isfile(file_path):
        print("File not found.")
        return

    filename = os.path.basename(file_path)
    name_bytes = filename.encode("utf-8")
    if len(name_bytes) > 65535:
        print("Filename is too long.")
        return

    file_size = os.path.getsize(file_path)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((SERVER_HOST, SERVER_PORT))
        print("Connected to TCP server.")

        client.sendall(struct.pack("!H", len(name_bytes)))
        client.sendall(name_bytes)
        client.sendall(struct.pack("!Q", file_size))

        with open(file_path, "rb") as file:
            while True:
                chunk = file.read(4096)
                if not chunk:
                    break
                client.sendall(chunk)

        response = client.recv(1024).decode("utf-8")
        print("Server:", response)

    print("File transfer completed.")


if __name__ == "__main__":
    main()
