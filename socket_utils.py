"""
Socket Programming Utilities
Common helper functions for socket programming.
"""
from socket import *

def get_local_ip():
    """Get local machine IP address."""
    try:
        s = socket(AF_INET, SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return 'localhost'

def validate_port(port):
    """Validate port number."""
    if isinstance(port, int) and 1024 <= port <= 65535:
        return True
    return False

def get_host_info():
    """Get hostname and IP information."""
    try:
        hostname = gethostname()
        ip_address = gethostbyname(hostname)
        return hostname, ip_address
    except Exception as e:
        return None, None

def create_tcp_socket():
    """Create and return a TCP socket."""
    return socket(AF_INET, SOCK_STREAM)

def create_udp_socket():
    """Create and return a UDP socket."""
    return socket(AF_INET, SOCK_DGRAM)

def send_file_tcp(sock, filename):
    """Send file over TCP socket."""
    try:
        with open(filename, 'rb') as f:
            while True:
                data = f.read(4096)
                if not data:
                    break
                sock.sendall(data)
        return True
    except Exception as e:
        print(f'Error sending file: {e}')
        return False

def receive_file_tcp(sock, filename):
    """Receive file over TCP socket."""
    try:
        with open(filename, 'wb') as f:
            while True:
                data = sock.recv(4096)
                if not data:
                    break
                f.write(data)
        return True
    except Exception as e:
        print(f'Error receiving file: {e}')
        return False
