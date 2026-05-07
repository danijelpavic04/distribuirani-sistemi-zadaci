import socket

HOST = '127.0.0.1'
PORT = 5001
IME_FAJLA = 'slika.jpg' 

def send_file():
    try:
        with open(IME_FAJLA, 'rb') as f:
            podaci = f.read()
    except FileNotFoundError:
        print(f"[GRESKA] Fajl {IME_FAJLA} nije pronadjen u radnom folderu!")
        return

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as klijent_socket:
        klijent_socket.connect((HOST, PORT))
        print(f"[KLIJENT] Povezan sa serverom")

        velicina = len(podaci)
        klijent_socket.sendall(str(velicina).encode('utf-8'))
        print(f"[KLIJENT] Poslato informacija o velicini: {velicina} bajtova")

        klijent_socket.sendall(podaci)
        print("[KLIJENT] Fajl poslat. Cekam obradjenu sliku od servera")

        velicina_str = klijent_socket.recv(1024).decode('utf-8')
        velicina_nova = int(velicina_str)

        primljeni_bajtovi = b''
        while len(primljeni_bajtovi) < velicina_nova:
            chunk = klijent_socket.recv(4096)
            if not chunk:
                break
            primljeni_bajtovi += chunk

        naziv_izlaza = "crno_bela_slika.jpg"
        with open(naziv_izlaza, 'wb') as f:
            f.write(primljeni_bajtovi)
        
        print(f"[KLIJENT] Uspesno primljena i sacuvana slika kao '{naziv_izlaza}'")

if __name__ == "__main__":
    send_file()