# zivot_zvijezde.py qp=1
# zivot zvijezde od oblaka do ostatka, masa odlucuje
import json
import hashlib

FAZE_SUNCE = [
    ("molekularni oblak", "gravitacija skuplja gas i prasinu"),
    ("protostar", "centar se grije, disk oko njega planete"),
    ("glavni niz", "fuzija H u He u jezgru, vaga pritisak gravitacija"),
    ("crveni div", "H u ljusci, jezgro He, povrsina se siri hladi"),
    ("bljesak helijuma", "He fuzija u C i O"),
    ("asimptotski div", "ljuske gore, vjetar nosi gas"),
    ("planetarna maglica", "gas odlazi, jezgro golo"),
    ("bijeli patuljak", "C O jezgro velicine Zemlje, hladi se"),
    ("crni patuljak", "daleka buducnost, svemir jos nema nijednog"),
]

# masa u masama Sunca, zivot glavni niz milijarde godina, kraj
ZVIJEZDE = [
    ("crveni patuljak", 0.3, 1000, "bijeli patuljak He"),
    ("Sunce", 1.0, 10, "bijeli patuljak C O"),
    ("zvijezda A", 2.0, 1, "bijeli patuljak C O"),
    ("zvijezda B", 8.0, 0.04, "bijeli patuljak O Ne ili supernova"),
    ("velika zvijezda", 15.0, 0.012, "supernova neutronska zvijezda"),
    ("vrlo velika", 25.0, 0.007, "supernova crna rupa"),
    ("najveca poznata okvirno", 200.0, 0.002, "crna rupa"),
]

def kraj_po_masi(masa):
    if masa < 8:
        return "bijeli patuljak"
    if masa < 20:
        return "neutronska zvijezda okvirno"
    return "crna rupa okvirno"

def main():
    print("ZIVOT ZVIJEZDE qp=1")
    print("faza Sunce", len(FAZE_SUNCE))
    for i, (ime, opis) in enumerate(FAZE_SUNCE, start=1):
        print(i, ime, opis)
    print("ZVIJEZDE PO MASI")
    rezultati = []
    for ime, masa, zivot, kraj in ZVIJEZDE:
        print(ime, "masa Sunca", masa,
              "glavni niz milijarde godina", zivot,
              "kraj", kraj,
              "pravilo", kraj_po_masi(masa))
        rezultati.append({"ime": ime, "masa_sunca": masa,
                          "zivot_milijarde_godina": zivot,
                          "kraj": kraj})
    print("Sunce starost 4.6 milijardi, glavni niz jos oko 5")
    print("Sunce fuzija svake sekunde 600 miliona tona H u He")
    print("od toga oko 4 miliona tona masa u svjetlost")
    print("Chandrasekhar granica bijeli patuljak 1.44 mase Sunca")
    print("iznad toga bijeli patuljak ne drzi, supernova tip Ia")
    print("zeljezo kraj fuzije, teze od zeljeza supernova")
    print("mi smo od pepela zvijezda, C O Ca Fe")
    zapis = {"qp": 1,
             "faze_sunce": [{"ime": i, "opis": o}
                            for i, o in FAZE_SUNCE],
             "zvijezde": rezultati,
             "chandrasekhar_masa_sunca": 1.44,
             "fali_jos": ["stanja svih 118",
                          "zivot Zemlje geoloska skala",
                          "skala brzine",
                          "crne rupe horizont i Hawking"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("zivot_zvijezde.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno zivot_zvijezde.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()