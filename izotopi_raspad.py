# izotopi_raspad.py qp=1
# izotopi, poluvrijeme, raspad kao vaga pola
import json
import hashlib
import math

# ime, protoni, neutroni, obilnost posto, poluvrijeme godine, raspad
IZOTOPI = [
    ("H-1 procij", 1, 0, 99.9885, None, "stabilan"),
    ("H-2 deuterij", 1, 1, 0.0115, None, "stabilan"),
    ("H-3 tricij", 1, 2, 0.0, 12.32, "beta minus u He-3"),
    ("He-3", 2, 1, 0.000137, None, "stabilan"),
    ("He-4", 2, 2, 99.999863, None, "stabilan"),
    ("C-12", 6, 6, 98.93, None, "stabilan"),
    ("C-13", 6, 7, 1.07, None, "stabilan"),
    ("C-14", 6, 8, 0.0, 5730, "beta minus u N-14"),
    ("N-14", 7, 7, 99.636, None, "stabilan"),
    ("N-15", 7, 8, 0.364, None, "stabilan"),
    ("O-16", 8, 8, 99.757, None, "stabilan"),
    ("O-18", 8, 10, 0.205, None, "stabilan"),
    ("K-40", 19, 21, 0.0117, 1.248e9, "beta i hvatanje elektrona"),
    ("Fe-56", 26, 30, 91.754, None, "stabilan vrh energije veze"),
    ("Co-60", 27, 33, 0.0, 5.2714, "beta minus u Ni-60 gama"),
    ("Sr-90", 38, 52, 0.0, 28.79, "beta minus u Y-90"),
    ("I-131", 53, 78, 0.0, 8.02 / 365.25, "beta minus u Xe-131"),
    ("Cs-137", 55, 82, 0.0, 30.08, "beta minus u Ba-137"),
    ("Pb-208", 82, 126, 52.4, None, "stabilan kraj lanaca"),
    ("U-235", 92, 143, 0.720, 7.04e8, "alfa u Th-231 fisija"),
    ("U-238", 92, 146, 99.274, 4.468e9, "alfa u Th-234"),
    ("Pu-239", 94, 145, 0.0, 24110, "alfa u U-235"),
]

def ostaje(pocetno, godine, poluvrijeme):
    return pocetno * (0.5 ** (godine / poluvrijeme))

def main():
    print("IZOTOPI RASPAD qp=1")
    print("izotopa", len(IZOTOPI))
    rezultati = {}
    for ime, protoni, neutroni, obilnost, poluvrijeme, raspad in IZOTOPI:
        maseni = protoni + neutroni
        print(ime, "protoni", protoni, "neutroni", neutroni,
              "maseni", maseni, "obilnost", obilnost,
              "poluvrijeme godina", poluvrijeme, raspad)
        rezultati[ime] = {
            "protoni": protoni, "neutroni": neutroni,
            "maseni": maseni, "obilnost_posto": obilnost,
            "poluvrijeme_godina": poluvrijeme, "raspad": raspad,
        }
    print("VAGA POLA C-14 pocetno 100")
    for korak in range(0, 11):
        godine = korak * 5730
        vrijednost = ostaje(100, godine, 5730)
        print("poluvremena", korak, "godina", godine,
              "ostaje", round(vrijednost, 4))
    assert abs(ostaje(100, 5730, 5730) - 50) < 1e-9
    assert abs(ostaje(100, 57300, 5730) - 100 / 1024) < 1e-9
    print("poslije 10 poluvremena ostaje 100/1024 True")
    print("DATIRANJE UGLJIKOM")
    for udio in [50, 25, 12.5, 1]:
        godine = -5730 * math.log2(udio / 100)
        print("udio posto", udio, "starost godina", round(godine))
    print("MEDICINA I-131 poluvrijeme dana 8.02")
    for dani in [0, 8.02, 16.04, 40.1, 80.2]:
        print("dana", dani, "ostaje posto",
              round(ostaje(100, dani, 8.02), 3))
    zapis = {"qp": 1, "izotopi": rezultati,
             "fali_jos": ["energija veze po nukleonu",
                          "antimaterija i kvarkovi",
                          "stanja svih 118",
                          "lanci raspada U-238 do Pb-206"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("izotopi_raspad.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno izotopi_raspad.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()