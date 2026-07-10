import json
from jinja2 import Template


with open('interface.json', 'r') as plik_json:
    dane = json.load(plik_json)

with open('szablon.jinja2', 'r') as plik_szablonu:
    szablon = Template(plik_szablonu.read())


wygenerowany_kod = szablon.render(dane)


with open('protokol.py', 'w') as plik_wyjsciowy:
    plik_wyjsciowy.write(wygenerowany_kod)

print("Wygenerowano plik protokol.py!")