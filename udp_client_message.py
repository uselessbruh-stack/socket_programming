"""
UDP Client with Continue Prompt
Sends messages with user prompt to continue/quit.
"""
from socket import *

def main():
    server_name = 'localhost'
    server_port = 12000
    
    try:
        client_socket = socket(AF_INET, SOCK_DGRAM)
        print(f'UDP Client - Connected to {server_name}:{server_port}\n')
        
        continue_chat = 'y'
        while continue_chat.lower() == 'y':
            message = input('Enter message: ')
            client_socket.sendto(message.encode(), (server_name, server_port))
            modified_message, server_address = client_socket.recvfrom(2048)
            print(f'From Server: {modified_message.decode()}\n')
            continue_chat = input('Continue? (y/n): ')
        
        client_socket.close()
    
    except Exception as e:
        print(f'Error: {e}')

if __name__ == '__main__':
    main()
