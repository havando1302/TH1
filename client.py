import socket

def client_program():

    host = "172.20.10.5"
    port = 5000

    client_socket = socket.socket()

    client_socket.connect((host, port))

    print("Connected to server")

    message = input("You: ")

    while message.lower().strip() != 'bye':

        client_socket.send(message.encode())

        data = client_socket.recv(1024).decode()

        print("Server:", data)

        message = input("You: ")

    client_socket.send(message.encode())

    data = client_socket.recv(1024).decode()

    print("Server:", data)

    client_socket.close()

if __name__ == '__main__':
    client_program()