# kalibracija_kljucevi.py qp=1
# FULL ROOT KALIBRACIJA KLJUCEVI READOUT TRAZENJE
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time

def pregledaj(objekat, putanja, dubina, zapisi):
    if dubina > 6:
        return
    if isinstance(objekat, dict):
        kljucevi = sorted([str(k) for k in objekat.keys()])
        zapis = {"putanja": putanja, "tip": "dict",
                 "kljuceva": len(kljucevi),
                 "kljucevi": kljucevi[:30]}
        zapisi.append(zapis)
        print("dict", putanja, "kljuceva", len(kljucevi),
              kljucevi[:15])
        for kljuc in objekat.keys():
            pregledaj(objekat[kljuc],
                      putanja + "/" + str(kljuc),
                      dubina + 1, zapisi)
    elif isinstance(objekat, list):
        tipovi = {}
        for v in objekat:
            ime = type(v).__name__
            if ime not in tipovi:
                tipovi[ime] = 0
            tipovi[ime] = tipovi[ime] + 1
        zapis = {"putanja": putanja, "tip": "list",
                 "duzina": len(objekat), "tipovi": tipovi}
        zapisi.append(zapis)
        print("list", putanja, "duzina", len(objekat),
              "tipovi", tipovi)
        if objekat:
            prvi = objekat[0]
            if isinstance(prvi, dict):
                print("list prvi rjecnik kljucevi",
                      sorted([str(k) for k in prvi.keys()]))
                for kljuc in prvi.keys():
                    print("list prvi", kljuc, prvi[kljuc])
            else:
                print("list prvih 5", objekat[:5])
            pregledaj(prvi, putanja + "[0]",
                      dubina + 1, zapisi)
            if len(objekat) > 1:
                pregledaj(objekat[-1],
                          putanja + "[-1]",
                          dubina + 1, zapisi)
    else:
        ime = putanja.lower()
        if "readout" in ime or "error" in ime:
            print("vrijednost", putanja, objekat)

def main():
    print("FULL ROOT KALIBRACIJA KLJUCEVI READOUT TRAZENJE")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("KALIBRACIJA KLJUCEVI qp=1")
    pocetak_vrijeme = time.time()
    with open("kalibracija_svjeza.json", encoding="utf-8") as f:
        kalibracija = json.load(f)
    print("tip vrha", type(kalibracija).__name__)
    zapisi = []
    pregledaj(kalibracija, "", 0, zapisi)
    print("ukupno zapisa pregleda", len(zapisi))
    kandidati = []
    for zapis in zapisi:
        putanja = zapis["putanja"].lower()
        if "readout" in putanja or "error" in putanja:
            kandidati.append(zapis)
            print("KANDIDAT", zapis)
    print("kandidata readout error", len(kandidati))
    liste_156 = []
    for zapis in zapisi:
        if zapis["tip"] == "list" and zapis["duzina"] == 156:
            liste_156.append(zapis)
            print("LISTA 156", zapis)
    print("lista duzine 156", len(liste_156))
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "zapisi": zapisi,
             "kandidati": kandidati,
             "liste_156": liste_156,
             "fali_jos": ["readout lista 156",
                          "USB ili drugi disk",
                          "RU dolazak", "A B dokaz"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("kalibracija_kljucevi.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno kalibracija_kljucevi.json sha256",
          zapis["sha256"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()