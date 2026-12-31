# Socket Programming Examples

A comprehensive collection of socket programming examples demonstrating TCP and UDP communication patterns in Python.

![Socket Programming Examples preview](./preview.png)

## Files Overview

### TCP Examples

#### `tcp_server.py` - Basic TCP Server
- Simple echo server
- Single client handling
- Converts input to uppercase and sends back

#### `tcp_client.py` - Basic TCP Client
- Connects to TCP server
- Sends messages and receives responses
- Interactive command-line interface

#### `tcp_echo_server.py` - TCP Echo Server with Threading
- Handles multiple concurrent clients
- Multi-threaded client handling
- Proper connection management
- Graceful shutdown

#### `tcp_echo_client.py` - TCP Echo Client (Enhanced)
- Improved error handling
- Connection validation
- User-friendly interface

#### `tcp_multi_client_server.py` - Advanced Multi-Client Server
- Class-based architecture
- Thread-safe client management
- Client tracking and statistics
- Professional implementation

### UDP Examples

#### `udp_server.py` - Basic UDP Server (Fixed)
- Listens for UDP datagrams
- Echoes messages back in uppercase
- Stateless operation

#### `udp_client.py` - Basic UDP Client
- Sends single messages and waits for response
- Interactive messaging
- Connection prompt

#### `udp_client_message.py` - UDP Client with Prompt
- Continues messaging with user prompt
- Session-based communication

#### `udp_echo_server.py` - UDP Echo Server (Enhanced)
- Cleaner implementation
- Better error handling
- Connection tracking

#### `udp_echo_client.py` - UDP Echo Client (Enhanced)
- Improved error handling
- User-friendly interface

#### `udp_bidirectional_client.py` - Bidirectional UDP Client
- Simultaneous send/receive
- Threading for async operation
- Interactive communication

### Utilities

#### `socket_utils.py` - Helper Functions
- Socket creation utilities
- File transfer over TCP
- IP address utilities
- Port validation

## Quick Start

### Running TCP Server-Client

Terminal 1 - Start server:
```bash
python tcp_echo_server.py
```

Terminal 2 - Start client:
```bash
python tcp_echo_client.py
```

### Running UDP Server-Client

Terminal 1 - Start server:
```bash
python udp_echo_server.py
```

Terminal 2 - Start client:
```bash
python udp_echo_client.py
```

## Key Concepts Covered

- **TCP (Transmission Control Protocol)**
  - Connection-oriented
  - Reliable, ordered delivery
  - Stream-based communication
  - Single and multi-client handling

- **UDP (User Datagram Protocol)**
  - Connectionless
  - Fast, minimal overhead
  - Datagram-based communication
  - Best-effort delivery

- **Threading**
  - Concurrent client handling
  - Asynchronous operations
  - Thread synchronization

- **Error Handling**
  - Connection errors
  - Data encoding/decoding
  - Graceful shutdown

## Requirements

- Python 3.6+
- Standard library only (socket, threading)

## Configuration

Edit the following variables in the scripts to customize:
- `server_port` - Server listening port (default: 12000)
- `server_name` - Server hostname/IP for clients (default: localhost)
- `timeout` - Socket timeout values
- `buffer_size` - Message buffer size

## Notes

- Use `localhost` or `127.0.0.1` for local testing
- For network communication, replace server address with actual IP
- UDP is faster but not reliable; TCP ensures reliability
- Threading allows handling multiple clients simultaneously
- Always close sockets properly to avoid resource leaks

## License

MIT License
