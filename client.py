# client.py
import socket
import sys

def send_ipc_message(message="Ping IPC Initialization", host='127.0.0.1', port=8080):
    # Create a TCP/IP socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    print(f"[CLIENT] Attempting connection to server at {host}:{port}...")
    try:
        # Connect to the server process
        client_socket.connect((host, port))
        print("[CLIENT] Connected successfully.")
        
        # Dispatch data payload encoded to bytes
        print(f"[CLIENT] Transmitting payload: '{message}'")
        client_socket.sendall(message.encode('utf-8'))
        
        # Await server verification echo
        data = client_socket.recv(1024)
        print(f"[CLIENT] Server Response Received: '{data.decode('utf-8')}'")
        
    except ConnectionRefusedError:
        print("[CLIENT] Error: Connection refused. Is the server running?")
    finally:
        # Close the socket interface
        client_socket.close()
        print("[CLIENT] Socket pipeline terminated.")

if __name__ == "__main__":
    # Allow custom message input from command line arguments if provided
    user_message = sys.argv[1] if len(sys.argv) > 1 else "Hello from Client Process!"
    send_ipc_message(message=user_message)