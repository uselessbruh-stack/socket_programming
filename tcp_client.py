"""
TCP Echo Client
Connects to TCP echo server and sends messages to be echoed back.
"""
from socket import *

def main():
    server_name = 'localhost'
    server_port = 12000
    
    try:
        client_socket = socket(AF_INET, SOCK_STREAM)
        client_socket.connect((server_name, server_port))
        print(f'Connected to server at {server_name}:{server_port}')
        print('Type "quit" to exit\n')
        
        while True:
            sentence = input('Input lowercase sentence: ')
            if sentence.lower() == 'quit':
                break
            
            client_socket.send(sentence.encode())
            modified_sentence = client_socket.recv(1024).decode()
            print(f'From Server: {modified_sentence}\n')
    
    except ConnectionRefusedError:
        print(f'Error: Could not connect to server at {server_name}:{server_port}')
    except Exception as e:
        print(f'Error: {e}')
    finally:
        client_socket.close()

if __name__ == '__main__':
    main()

