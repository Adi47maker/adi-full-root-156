# zivot_zemlje.py qp=1
# geoloska skala, milijarde godina unazad
import json
import hashlib

STAROST_ZEMLJE = 4.54

# ime, milijarde godina unazad, opis
DOGADJAJI = [
    ("Zemlja nastaje", 4.54, "disk oko Sunca, sudari grade planetu"),
    ("Mjesec nastaje", 4.51, "udar tijela velicine Marsa"),
    ("oceani", 4.4, "voda tecna, kora se hladi"),
    ("zivot prvi tragovi", 3.8, "hemija postaje celija"),
    ("fotosinteza", 3.4, "bakterije koriste svjetlost"),
    ("kisik u atmosferi", 2.4, "velika oksidacija, otrov za tada zivot"),
    ("eukarioti celija sa jezgrom", 2.1, "mitohondrija ulazi u celiju"),
    ("vise celija", 1.5, "celije zajedno, podjela rada"),
    ("slozeni zivot kambrij", 0.541, "oci noge ljusture brzo"),
    ("ribe", 0.53, "kicma pocinje"),
    ("biljke na kopnu", 0.47, "zeleno kopno"),
    ("zivotinje na kopnu", 0.375, "ribe izlaze, udovi"),
    ("suma i ugalj", 0.359, "drvece, kisik visok"),
    ("dinosaurusi pocetak", 0.24, "poslije velikog izumiranja"),
    ("sisari pocetak", 0.225, "mali, nocni, dlaka"),
    ("cvjetnice", 0.13, "cvijet i plod, pcele"),
    ("dinosaurusi izumiru", 0.066, "asteroid, sisari se sire"),
    ("covjek Homo sapiens", 0.0003, "300000 godina"),
    ("poljoprivreda", 0.000012, "12000 godina, sela gradovi"),
    ("danas", 0.0, "mi"),
]

def main():
    print("ZIVOT ZEMLJE qp=1")
    print("dogadjaja", len(DOGADJAJI))
    print("starost Zemlje milijarde godina", STAROST_ZEMLJE)
    rezultati = []
    for ime, unazad, opis in DOGADJAJI:
        proslo = STAROST_ZEMLJE - unazad
        udio = proslo / STAROST_ZEMLJE * 100
        print(ime, "unazad milijarde", unazad,
              "udio starosti Zemlje posto", round(udio, 4), opis)
        rezultati.append({"ime": ime,
                          "milijarde_godina_unazad": unazad,
                          "udio_posto": udio, "opis": opis})
    print("zivot postoji udio Zemlje posto",
          round(3.8 / STAROST_ZEMLJE * 100, 2))
    print("slozeni zivot udio posto",
          round(0.541 / STAROST_ZEMLJE * 100, 2))
    print("covjek udio posto",
          0.0003 / STAROST_ZEMLJE * 100)
    print("ako je Zemlja godina, covjek zadnjih minuta",
          round(0.0003 / STAROST_ZEMLJE * 365.25 * 24 * 60, 2))
    print("ako je Zemlja dan, covjek zadnjih sekundi",
          round(0.0003 / STAROST_ZEMLJE * 24 * 3600, 2))
    zapis = {"qp": 1, "starost_zemlje_milijarde": STAROST_ZEMLJE,
             "dogadjaji": rezultati,
             "fali_jos": ["stanja svih 118",
                          "skala brzine",
                          "crne rupe horizont i Hawking",
                          "evolucija covjeka linija"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("zivot_zemlje.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno zivot_zemlje.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()