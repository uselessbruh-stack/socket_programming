"""
UDP Echo Server
Listens for UDP messages and echoes them back in uppercase.
"""
from socket import *
import time

def main():
    server_port = 12000
    server_socket = socket(AF_INET, SOCK_DGRAM)
    server_socket.bind(('', server_port))
    print(f'UDP Server ready to receive on port {server_port}')
    
    try:
        while True:
            message, client_address = server_socket.recvfrom(2048)
            modified_message = message.decode().upper()
            server_socket.sendto(modified_message.encode(), client_address)
            print(f'From {client_address}: {message.decode()} -> Sent: {modified_message}')
    
    except KeyboardInterrupt:
        print('\nServer shutting down')
    finally:
        server_socket.close()

if __name__ == '__main__':
    main()
