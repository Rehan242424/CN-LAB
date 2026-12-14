import socket

# Create UDP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

# Server IP address and port
server_address = ('127.0.0.1', 12345)

# Bind socket to the address
server_socket.bind(server_address)

print("UDP Server is running...")
print("Waiting for client messages...")

while True:
    # Receive message and client address
    message, client_address = server_socket.recvfrom(1024)

    print("Client:", message.decode())
    print("Client Address:", client_address)

    # Prepare and send response
    response = "Message received by UDP Server"
    server_socket.sendto(response.encode(), client_address)
