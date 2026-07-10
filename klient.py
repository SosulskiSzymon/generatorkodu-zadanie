import socket
import time
from protokol import Punkt # Importujemy wygenerowaną klasę!

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    
  
    moj_punkt = Punkt(15, 42)
    
    print(f"Wysyłam punkt: X={moj_punkt.x}, Y={moj_punkt.y}")
    
  
    dane_binarne = moj_punkt.serializuj()
    
    s.sendall(dane_binarne)
    print("Wysłano!")