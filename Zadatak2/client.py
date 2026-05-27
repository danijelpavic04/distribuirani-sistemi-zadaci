import socket
import time
import sys

SERVER_HOST = '127.0.0.1'
SERVER_PORT = 65432

def send_logs(client_id):
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        client_socket.connect((SERVER_HOST, SERVER_PORT))
        print(f"[KLIJENT {client_id}] Povezan na server.")
        
        for i in range(1, 4):
            poruka = f"Klijent {client_id} - Log poruka broj {i}"
            
            client_socket.sendall(poruka.encode('utf-8'))
            print(f"[KLIJENT {client_id}] Poslato: '{poruka}'")
            
            time.sleep(2)
            
    except ConnectionRefusedError:
        print(f"[GREŠKA] Nemoguće povezivanje sa serverom. Da li je server pokrenut?")
    finally:
        client_socket.close()
        print(f"[KLIJENT {client_id}] Veza zatvorena.")

if __name__ == "__main__":
    klijent_id = sys.argv[1] if len(sys.argv) > 1 else "1"
    send_logs(klijent_id)