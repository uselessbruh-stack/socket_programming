"""
TCP Echo Server
Basic server that listens for TCP connections and echoes messages back in uppercase.
"""
from socket import *

def main():
    server_port = 12000
    server_socket = socket(AF_INET, SOCK_STREAM)
    server_socket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
    server_socket.bind(('', server_port))
    server_socket.listen(1)
    print(f'Server listening on port {server_port}')
    
    try:
        while True:
            connection_socket, addr = server_socket.accept()
            print(f'Connected by {addr}')
            
            try:
                while True:
                    sentence = connection_socket.recv(1024).decode()
                    if not sentence:
                        break
                    capitalized_sentence = sentence.upper()
                    connection_socket.send(capitalized_sentence.encode())
                    print(f'From {addr}: {sentence} -> {capitalized_sentence}')
            
            except Exception as e:
                print(f'Error: {e}')
            finally:
                connection_socket.close()
    
    except KeyboardInterrupt:
        print('\nServer shutting down')
    finally:
        server_socket.close()

if __name__ == '__main__':
    main()

