import socket
import threading

HOST = '127.0.0.1'  
PORT = 65432        

print_lock = threading.Lock()

def handle_client(client_socket, client_address):
    """
    Funkcija koju izvršava posebna nit za svakog povezanog klijenta.
    """
    with print_lock:
        print(f"[NOVA VEZA] Klijent {client_address} se uspešno povezao.")
    
    try:
        while True:
            data = client_socket.recv(1024)
            
            if not data:
                break
                
            log_message = data.decode('utf-8')
            
            with print_lock:
                print(f"[{client_address[0]}:{client_address[1]}] LOG: {log_message}")
                
    except ConnectionResetError:
        pass
    finally:
        client_socket.close()
        with print_lock:
            print(f"[DISKONEKCIJA] Klijent {client_address} je prekinuo vezu.")

def start_server():
    """
    Glavna funkcija servera koja prihvata dolazne veze.
    """
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    server_socket.bind((HOST, PORT))
    
    server_socket.listen()
    print(f"[POKRENUT] Server sluša na adresi {HOST}:{PORT}...")

    try:
        while True:
            client_socket, client_address = server_socket.accept()
            
            client_thread = threading.Thread(
                target=handle_client, 
                args=(client_socket, client_address)
            )
            
            client_thread.start()
            
            with print_lock:
                print(f"[AKTIVNE VEZE] {threading.active_count() - 1}")
                
    except KeyboardInterrupt:
        print("\n[GAŠENJE] Server se gasi...")
    finally:
        server_socket.close()

if __name__ == "__main__":
    start_server()