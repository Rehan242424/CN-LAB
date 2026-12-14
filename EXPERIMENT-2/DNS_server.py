import socket

HOST = "127.0.0.1"
PORT = 5000
BUFFER_SIZE = 1024


def resolve_domain(domain: str) -> str:
    """Return the IPv4 addresses for a domain, or a readable error."""
    if not domain:
        return "Error: Please send a domain name."

    try:
        ip_addresses = socket.gethostbyname_ex(domain)[2]
    except socket.gaierror:
        return "Error: Domain name could not be resolved."

    if ip_addresses:
        return "IP Address(es): " + ", ".join(ip_addresses)
    return "No IP address found."


def main() -> None:
    # Create an IPv4 TCP socket and allow quick restart after shutdown.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((HOST, PORT))
        server_socket.listen(5)

        print(f"DNS Server is running on {HOST}:{PORT}...")
        print("Waiting for client connections...")

        while True:
            client_socket, address = server_socket.accept()
            print("Connected to:", address)

            with client_socket:
                try:
                    data = client_socket.recv(BUFFER_SIZE)
                    domain = data.decode("utf-8").strip()
                    print("Received domain:", domain)
                    response = resolve_domain(domain)
                except UnicodeDecodeError:
                    response = "Error: Invalid query received."
                except OSError as error:
                    response = f"Error: Could not process request: {error}"

                client_socket.sendall(response.encode("utf-8"))
                print("Response sent:", response)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nDNS Server stopped.")
        