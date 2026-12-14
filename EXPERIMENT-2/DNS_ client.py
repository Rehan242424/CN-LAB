import socket

# Server IP address and port number
HOST = "127.0.0.1"
PORT = 5000

# Create a TCP socket
client_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

try:
    # Connect to DNS server
    client_socket.connect((HOST, PORT))

    # Accept domain name from user
    domain = input("Enter domain name: ").strip()

    # Send domain name to server
    client_socket.sendall(domain.encode("utf-8"))

    # Receive IP address from server
    response = client_socket.recv(4096).decode("utf-8")

    # Display result
    print("\nDNS Resolution Result:")
    print(response)

except ConnectionRefusedError:
    print("Error: DNS server is not running.")
except OSError as error:
    print("Network error:", error)
finally:
    # Close connection
    client_socket.close()
    