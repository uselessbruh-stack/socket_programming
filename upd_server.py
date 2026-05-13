from socket import *
import threading
import time

serverPort = 12000
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(('', serverPort))
serverSocket.setblocking(False)
print('The server is ready to receive')

received_messages = []
lock = threading.Lock()

def receive_messages():
    while True:
        try:
            message, clientAddress = serverSocket.recvfrom(2048)
            with lock:
                received_messages.append((message, clientAddress))
        except:
            pass
        time.sleep(0.01)

def send_responses():
    while True:
        with lock:
            if received_messages:
                message, clientAddress = received_messages.pop(0)
                modifiedMessage = message.decode().upper()
                try:
                    serverSocket.sendto(modifiedMessage.encode(), clientAddress)
                    print(f'Sent to {clientAddress}: {modifiedMessage}')
                except:
                    pass
        time.sleep(0.01)

recv_thread = threading.Thread(target=receive_messages, daemon=True)
send_thread = threading.Thread(target=send_responses, daemon=True)

recv_thread.start()
send_thread.start()

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print('Server shutting down')
    serverSocket.close()
