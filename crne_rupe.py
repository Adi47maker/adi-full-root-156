# crne_rupe.py qp=1
# horizont Schwarzschild radijus Hawking temperatura
import json
import hashlib
import math

G = 6.67430e-11
C = 299792458
HBAR = 1.054571817e-34
KB = 1.380649e-23
MASA_SUNCA = 1.9885e30

TIJELA = [
    ("covjek 70 kg", 70),
    ("planina Everest okvirno", 1e15),
    ("Mjesec", 7.342e22),
    ("Zemlja", 5.9722e24),
    ("Jupiter", 1.8982e27),
    ("Sunce", MASA_SUNCA),
    ("crna rupa 10 Sunca", 10 * MASA_SUNCA),
    ("crna rupa centar galaksije", 4.3e6 * MASA_SUNCA),
    ("crna rupa M87", 6.5e9 * MASA_SUNCA),
]

def radijus(masa):
    return 2 * G * masa / (C * C)

def hawking_temperatura(masa):
    return HBAR * C ** 3 / (8 * math.pi * G * masa * KB)

def vrijeme_isparavanja_godina(masa):
    sekunde = 5120 * math.pi * G * G * masa ** 3 / (HBAR * C ** 4)
    return sekunde / (365.25 * 24 * 3600)

def main():
    print("CRNE RUPE qp=1")
    print("tijela", len(TIJELA))
    rezultati = []
    for ime, masa in TIJELA:
        rs = radijus(masa)
        temp = hawking_temperatura(masa)
        godine = vrijeme_isparavanja_godina(masa)
        print(ime, "masa kg", masa,
              "Schwarzschild radijus m", rs,
              "Hawking K", temp,
              "isparavanje godina", godine)
        rezultati.append({"ime": ime, "masa_kg": masa,
                          "radijus_m": rs,
                          "hawking_k": temp,
                          "isparavanje_godina": godine})
    print("Zemlja radijus oko 8.87 mm, zrno")
    print("Sunce radijus oko 2953 m, oko 3 km")
    print("covjek radijus oko 1e-25 m, manje od protona")
    assert abs(radijus(MASA_SUNCA) - 2953) < 5
    assert abs(radijus(5.9722e24) - 0.00887) < 0.0001
    print("provjera Sunce Zemlja True")
    print("HORIZONT")
    print("iznutra brzina bijega veca od c, nista ne izlazi")
    print("vrijeme za vanjskog posmatraca staje na horizontu")
    print("HAWKING")
    print("par cestica na horizontu, jedna pada druga bjezi")
    print("crna rupa gubi masu, temperatura raste kad masa pada")
    print("crna rupa Sunce hladnija od CMB 2.725 K")
    print("zato sada raste, ne isparava neto")
    print("informacijski paradoks ne rijesen do kraja")
    zapis = {"qp": 1, "tijela": rezultati,
             "fali_jos": ["stanja svih 118",
                          "evolucija covjeka linija",
                          "relativnost E mc2 gama racun",
                          "kvantno racunanje kubit kapije"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("crne_rupe.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno crne_rupe.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()