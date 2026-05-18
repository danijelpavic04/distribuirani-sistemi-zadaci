import os

class StorageServer:
    def __init__(self, name):
        self.name = name
        self.files = set()  

    def add_file(self, file_path):
        self.files.add(file_path)

    def has_file(self, file_path):
        return file_path in self.files

    def read_file(self, file_path):
        if self.has_file(file_path):
            return f"[Sadrzaj fajla sa {self.name}]: Uspesno procitan fajl '{file_path}'"
        return None


class Middleware:
    def __init__(self):
        self.servers = {}

    def register_server(self, server_name, server_object):
        self.servers[server_name] = server_object
        print(f"[Middleware]: Registrovan server '{server_name}'")

    def parse_path(self, global_path):
        parts = [p for p in global_path.split('/') if p]
        if not parts:
            return None, ""
        
        server_name = parts[0]
        local_path = "/" + "/".join(parts[1:])
        return server_name, local_path

    def resolve_request(self, global_path):
        print(f"\n[Middleware]: Primljen zahtev za putanju: '{global_path}'")
        
        server_name, local_path = self.parse_path(global_path)

        if server_name not in self.servers:
            return f"Greska: Server '{server_name}' ne postoji u sistemu."

        target_server = self.servers[server_name]

        if target_server.has_file(local_path):
            return target_server.read_file(local_path)

        print(f"[Middleware]: Fajl nije nadjen. Pokrecem pretragu najblize postojece putanje...")
        
        parts = [p for p in local_path.split('/') if p]
        
        while parts:
            parts.pop() 
            current_check_path = "/" + "/".join(parts)

            if current_check_path == "/":
                return f"Fajl ne postoji. Najbliza postojeca putanja: /{server_name}/"
            
            for registered_file in target_server.files:
                if registered_file.startswith(current_check_path + "/"):
                    return f"Fajl ne postoji. Najbliza postojeca putanja: /{server_name}{current_check_path}"

        return f"Fajl ne postoji. Najbliza postojeca putanja: /{server_name}/"
    
if __name__ == "__main__":
    middleware = Middleware()

    server1 = StorageServer("server1")
    server1.add_file("/data/folder/file.txt")
    server1.add_file("/data/images/photo.png")
    middleware.register_server("server1", server1)

    server2 = StorageServer("server2")
    server2.add_file("/projects/distributed/notes.md")
    middleware.register_server("server2", server2)

    print("SIMULACIJA ZAHTEVA KLIJENATA")

    zahtev_1 = "/server1/data/folder/file.txt"
    odgovor_1 = middleware.resolve_request(zahtev_1)
    print(f"KLIJENT PRIMIO -> {odgovor_1}")

    zahtev_2 = "/server1/data/folder/nepostojeci_fajl.txt"
    odgovor_2 = middleware.resolve_request(zahtev_2)
    print(f"KLIJENT PRIMIO -> {odgovor_2}")

    zahtev_3 = "/server1/data/nema_ovog_foldera/ni_ovog/fajl.txt"
    odgovor_3 = middleware.resolve_request(zahtev_3)
    print(f"KLIJENT PRIMIO -> {odgovor_3}")

    zahtev_4 = "/server2/pogresan_root/fajl.txt"
    odgovor_4 = middleware.resolve_request(zahtev_4)
    print(f"KLIJENT PRIMIO -> {odgovor_4}")