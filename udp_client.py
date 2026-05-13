"""
UDP Echo Client (Simple)
Sends a message to UDP server and receives response.
"""
from socket import *

def main():
    server_name = 'localhost'
    server_port = 12000
    
    try:
        client_socket = socket(AF_INET, SOCK_DGRAM)
        print(f'Connected to UDP server at {server_name}:{server_port}')
        print('Type "quit" to exit\n')
        
        while True:
            message = input('Enter message: ')
            if message.lower() == 'quit':
                break
            
            client_socket.sendto(message.encode(), (server_name, server_port))
            modified_message, server_address = client_socket.recvfrom(2048)
            print(f'From Server: {modified_message.decode()}\n')
    
    except Exception as e:
        print(f'Error: {e}')
    finally:
        client_socket.close()

if __name__ == '__main__':
    main()

