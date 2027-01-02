# tamna_materija.py qp=1
# svemir vaga 100 posto, znamo i ne znamo odvojeno
import json
import hashlib

SASTAV = [
    ("obicna materija atomi", 4.9,
     "zvijezde planete gas prasina mi"),
    ("tamna materija", 26.8,
     "gravitacija drzi galaksije, ne svijetli"),
    ("tamna energija", 68.3,
     "ubrzava sirenje svemira"),
]

ZNAMO = [
    "galaksije se vrte prebrzo za vidljivu masu",
    "gravitacijska leca savija svjetlost vise nego vidljiva masa",
    "kosmicka pozadina mjeri sastav svemira",
    "sirenje svemira se ubrzava, supernova mjerenja",
    "sudar jata galaksija odvaja gas od gravitacije",
]

NE_ZNAMO = [
    "koja cestica je tamna materija, nije nadjena",
    "sta je tamna energija, konstanta ili polje",
    "zasto tamna energija bas ovolika",
    "ima li tamna materija interakciju osim gravitacije",
]

KANDIDATI = [
    ("WIMP", "teska cestica slaba interakcija, trazi se pod zemljom"),
    ("aksion", "vrlo lagana cestica, trazi se magnetima"),
    ("sterilni neutrino", "neutrino koji ne osjeca slabu silu"),
    ("primordijalne crne rupe", "crne rupe iz ranog svemira"),
]

def main():
    print("TAMNA MATERIJA ENERGIJA qp=1")
    zbir = 0
    for ime, posto, opis in SASTAV:
        print(ime, "posto", posto, opis)
        zbir += posto
    print("zbir posto", round(zbir, 2), "vaga 100", abs(zbir - 100) < 0.01)
    assert abs(zbir - 100) < 0.01
    vidljivo = SASTAV[0][1]
    tamno = SASTAV[1][1] + SASTAV[2][1]
    print("vidljivo posto", vidljivo, "tamno posto", round(tamno, 2))
    print("tamno prema vidljivom puta", round(tamno / vidljivo, 2))
    print("ZNAMO", len(ZNAMO))
    for stavka in ZNAMO:
        print("znamo", stavka)
    print("NE ZNAMO", len(NE_ZNAMO))
    for stavka in NE_ZNAMO:
        print("ne znamo", stavka)
    print("KANDIDATI TAMNA MATERIJA")
    for ime, opis in KANDIDATI:
        print("kandidat", ime, opis)
    print("obicna materija od toga zvijezde mali dio")
    print("vecina obicne materije je gas medju galaksijama")
    zapis = {"qp": 1,
             "sastav": [{"ime": i, "posto": p, "opis": o}
                        for i, p, o in SASTAV],
             "zbir_posto": zbir,
             "znamo": ZNAMO, "ne_znamo": NE_ZNAMO,
             "kandidati": [{"ime": i, "opis": o}
                           for i, o in KANDIDATI],
             "fali_jos": ["stanja svih 118",
                          "skala mase i energije",
                          "skala temperature",
                          "veliki prasak vremenska linija"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("tamna_materija.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno tamna_materija.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()