"""
TCP Echo Server
Listens for client connections and echoes back received messages in uppercase.
"""
from socket import *
import threading

def handle_client(connection_socket, addr):
    """Handle individual client connections."""
    print(f'Connected by {addr}')
    try:
        while True:
            sentence = connection_socket.recv(1024).decode()
            if not sentence:
                break
            capitalized_sentence = sentence.upper()
            connection_socket.send(capitalized_sentence.encode())
            print(f'From {addr}: {sentence} -> Sent: {capitalized_sentence}')
    except Exception as e:
        print(f'Error with {addr}: {e}')
    finally:
        connection_socket.close()

def main():
    server_port = 12000
    server_socket = socket(AF_INET, SOCK_STREAM)
    server_socket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
    server_socket.bind(('', server_port))
    server_socket.listen(5)
    print(f'Server listening on port {server_port}')
    
    try:
        while True:
            connection_socket, addr = server_socket.accept()
            # Handle each client in a separate thread
            client_thread = threading.Thread(target=handle_client, args=(connection_socket, addr))
            client_thread.daemon = True
            client_thread.start()
    except KeyboardInterrupt:
        print('\nServer shutting down')
    finally:
        server_socket.close()

if __name__ == '__main__':
    main()
