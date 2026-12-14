import socket

# Create UDP socket
client_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

# Server address
server_address = ('127.0.0.1', 12345)

print("UDP Client Started")

while True:
    message = input("Enter message (exit to quit): ")

    if message.lower() == "exit":
        break

    # Send message to server
    client_socket.sendto(message.encode(), server_address)

    # Receive server response
    response, server = client_socket.recvfrom(1024)
    print("Server Response:", response.decode())

client_socket.close()
