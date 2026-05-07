import socket

def server_program():

    host = "0.0.0.0"
    port = 5000

    server_socket = socket.socket()

    server_socket.bind((host, port))

    server_socket.listen(2)

    print("Server is running...")
    print("Waiting for connection...")

    conn, address = server_socket.accept()

    print("Connection from:", address)

    while True:

        data = conn.recv(1024).decode()

        if not data:
            break

        print("Client:", data)

        if data == "hello":
            response = "Hello ban Ha Van Do - 23010406"

        elif data == "hi":
            response = "Hello ban Nguyen Quang Tho - 23010162"

        elif data.lower() == "bye":
            response = "Goodbye!"
            conn.send(response.encode())
            break

        else:
            response = "Server nhan: " + data

        conn.send(response.encode())

    conn.close()

if __name__ == '__main__':
    server_program()