import socket
from PIL import Image
import io

HOST = '127.0.0.1'
PORT = 5001

def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((HOST, PORT))
        server_socket.listen()
        print(f"[SERVER] Server pokrenut i slusa na {HOST}:{PORT}")

        conn, addr = server_socket.accept()
        with conn:
            print(f"[SERVER] Klijent povezan sa {addr}")

            velicina_str = conn.recv(1024).decode('utf-8')
            if not velicina_str:
                return
            
            velicina = int(velicina_str)
            print(f"[SERVER] Ocekujem sliku od {velicina} bajtova")

            primljeni_bajtovi = b''
            while len(primljeni_bajtovi) < velicina:
                chunk = conn.recv(4096)
                if not chunk:
                    break
                primljeni_bajtovi += chunk

            print("[SERVER] Pretvaram sliku u crno-belu")
            slika = Image.open(io.BytesIO(primljeni_bajtovi))
            crno_bela_slika = slika.convert('L')

            temp_putanja = "temp_crno_bela.jpg"
            crno_bela_slika.save(temp_putanja, format="JPEG")

            with open(temp_putanja, 'rb') as f:
                podaci_za_slanje = f.read()
            
            velicina_nova = len(podaci_za_slanje)
            conn.sendall(str(velicina_nova).encode('utf-8'))
            
            import time
            time.sleep(0.1) 
            
            conn.sendall(podaci_za_slanje)
            print(f"[SERVER] Obradjena slika poslata klijentu ({velicina_nova} bajtova)")

if __name__ == "__main__":
    start_server()