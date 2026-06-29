# server.py
import socket

def run_server(host='127.0.0.1', port=8080):
    # Create a TCP/IP socket
    # AF_INET specifies IPv4, SOCK_STREAM specifies TCP
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Allow immediate reuse of the port after stopping the server
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    # Bind the socket to the address and port
    server_socket.bind((host, port))
    
    # Listen for incoming connections (queue up to 1 connection)
    server_socket.listen(1)
    print(f"[SERVER] Listening for client connections on {host}:{port}...")
    
    try:
        while True:
            # Wait for a connection blockingly
            client_socket, client_address = server_socket.accept()
            print(f"[SERVER] Connection established with client: {client_address}")
            
            try:
                # Receive data from the client (buffer size 1024 bytes)
                data = client_socket.recv(1024)
                if data:
                    decrypted_message = data.decode('utf-8')
                    print(f"[SERVER] Received message: '{decrypted_message}'")
                    
                    # Construct and send an IPC response payload
                    response = f"ACK: Server successfully processed message: '{decrypted_message}'"
                    client_socket.sendall(response.encode('utf-8'))
                    print("[SERVER] Acknowledgment dispatched to client.")
            finally:
                # Clean up the client connection connection
                client_socket.close()
                print("[SERVER] Client connection connection closed.\n")
                
    except KeyboardInterrupt:
        print("\n[SERVER] Shutting down server gracefully.")
    finally:
        server_socket.close()

if __name__ == "__main__":
    run_server()