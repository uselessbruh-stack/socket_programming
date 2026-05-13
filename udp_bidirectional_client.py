"""
UDP Bidirectional Client-Server
UDP client that can send and receive messages simultaneously using threading.
"""
from socket import *
import threading
import time

def send_messages(client_socket, server_address):
    """Send messages to server."""
    try:
        while True:
            message = input('Send: ')
            if message.lower() == 'quit':
                break
            client_socket.sendto(message.encode(), server_address)
    except Exception as e:
        print(f'Send error: {e}')

def receive_messages(client_socket):
    """Receive messages from server."""
    try:
        while True:
            message, _ = client_socket.recvfrom(2048)
            print(f'\nReceived: {message.decode()}')
            print('Send: ', end='', flush=True)
    except Exception as e:
        print(f'Receive error: {e}')

def main():
    server_name = 'localhost'
    server_port = 12000
    
    try:
        client_socket = socket(AF_INET, SOCK_DGRAM)
        print(f'Connected to UDP server at {server_name}:{server_port}')
        print('Type "quit" to exit\n')
        
        # Create threads for sending and receiving
        send_thread = threading.Thread(
            target=send_messages,
            args=(client_socket, (server_name, server_port)),
            daemon=True
        )
        recv_thread = threading.Thread(
            target=receive_messages,
            args=(client_socket,),
            daemon=True
        )
        
        send_thread.start()
        recv_thread.start()
        
        send_thread.join()
        client_socket.close()
    
    except Exception as e:
        print(f'Error: {e}')

if __name__ == '__main__':
    main()
