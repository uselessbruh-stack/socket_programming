"""
TCP Multi-Client Server
Advanced TCP server handling multiple concurrent client connections with threading.
"""
from socket import *
import threading
import time

class TCPServer:
    def __init__(self, port=12000, max_connections=5):
        self.port = port
        self.max_connections = max_connections
        self.server_socket = None
        self.client_count = 0
        self.lock = threading.Lock()
    
    def handle_client(self, connection_socket, addr, client_id):
        """Handle individual client connection."""
        print(f'[Client {client_id}] Connected from {addr}')
        try:
            while True:
                sentence = connection_socket.recv(1024).decode()
                if not sentence:
                    break
                
                capitalized_sentence = sentence.upper()
                connection_socket.send(capitalized_sentence.encode())
                print(f'[Client {client_id}] {sentence} -> {capitalized_sentence}')
        
        except Exception as e:
            print(f'[Client {client_id}] Error: {e}')
        finally:
            connection_socket.close()
            with self.lock:
                self.client_count -= 1
            print(f'[Client {client_id}] Disconnected (Active clients: {self.client_count})')
    
    def start(self):
        """Start the server."""
        self.server_socket = socket(AF_INET, SOCK_STREAM)
        self.server_socket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
        self.server_socket.bind(('', self.port))
        self.server_socket.listen(self.max_connections)
        print(f'TCP Server listening on port {self.port}')
        
        try:
            client_id = 0
            while True:
                connection_socket, addr = self.server_socket.accept()
                
                with self.lock:
                    self.client_count += 1
                    client_id += 1
                    current_id = client_id
                
                # Handle each client in a separate thread
                client_thread = threading.Thread(
                    target=self.handle_client,
                    args=(connection_socket, addr, current_id)
                )
                client_thread.daemon = True
                client_thread.start()
        
        except KeyboardInterrupt:
            print('\nServer shutting down')
        finally:
            self.server_socket.close()

def main():
    server = TCPServer(port=12000)
    server.start()

if __name__ == '__main__':
    main()
