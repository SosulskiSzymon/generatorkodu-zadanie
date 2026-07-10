import socket
from protokol import Punkt # Importujemy wygenerowaną klasę!

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print("Serwer nasłuchuje...")
    
    conn, addr = s.accept()
    with conn:
        print(f"Połączono z {addr}")
        while True:
            dane_binarne = conn.recv(1024)
            if not dane_binarne:
                break
            
            # Używamy WYGENEROWANEJ metody deserializacji
            odebrany_punkt = Punkt.deserializuj(dane_binarne)
            print(f"Otrzymano punkt: X={odebrany_punkt.x}, Y={odebrany_punkt.y}")