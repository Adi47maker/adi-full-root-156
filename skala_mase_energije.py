# skala_mase_energije.py qp=1
# skala mase kg i energije dzul, logaritam
import json
import hashlib
import math

MASE = [
    ("elektron", 9.1093837e-31),
    ("proton", 1.67262192e-27),
    ("atom ugljika C-12", 1.99264688e-26),
    ("molekula vode", 2.9915e-26),
    ("DNK covjeka jedna celija", 6e-15),
    ("bakterija", 1e-15),
    ("celija ljudska", 1e-12),
    ("zrno pijeska", 5e-7),
    ("kap vode", 5e-5),
    ("novcic", 0.005),
    ("covjek", 70),
    ("auto", 1500),
    ("plavi kit", 150000),
    ("avion pun", 400000),
    ("piramida Keopsova", 6e9),
    ("asteroid 1 km", 1.4e12),
    ("Mjesec", 7.342e22),
    ("Zemlja", 5.9722e24),
    ("Jupiter", 1.8982e27),
    ("Sunce", 1.9885e30),
    ("crna rupa centar galaksije", 8.6e36),
    ("Mlijecni put", 2.98e42),
    ("vidljivi svemir obicna materija okvirno", 1.5e53),
]

ENERGIJE = [
    ("foton vidljive svjetlosti", 3.2e-19),
    ("veza molekule", 5e-19),
    ("ATP hidroliza jedna molekula", 5e-20),
    ("udar komarca krila", 1e-6),
    ("srce jedan otkucaj rad", 1),
    ("covjek skok", 300),
    ("hrana dan 2000 kcal", 8.368e6),
    ("litra benzina", 3.4e7),
    ("munja", 1e9),
    ("bomba Hirosima", 6.3e13),
    ("1 gram mase E mc2", 8.987551787368176e13),
    ("zemljotres magnituda 9", 2e18),
    ("Sunce svjetlost jedna sekunda", 3.828e26),
    ("supernova svjetlost i kineticka", 1e44),
    ("supernova neutrini ukupno", 3e46),
    ("sudar crnih rupa gravitacijski valovi", 5e47),
]

def ispisi(ime_skale, podaci, jedinica):
    print(ime_skale, "tacaka", len(podaci))
    sortirano = sorted(podaci, key=lambda x: x[1])
    rezultati = []
    for ime, vrijednost in sortirano:
        log = math.log10(vrijednost)
        print(ime, jedinica, vrijednost, "log10", round(log, 2))
        rezultati.append({"ime": ime, "vrijednost": vrijednost,
                          "log10": log})
    raspon = math.log10(sortirano[-1][1] / sortirano[0][1])
    print(ime_skale, "raspon redova", round(raspon, 2))
    return rezultati, raspon

def main():
    print("SKALA MASE ENERGIJE qp=1")
    mase, raspon_mase = ispisi("MASA", MASE, "kg")
    energije, raspon_energije = ispisi("ENERGIJA", ENERGIJE, "dzul")
    print("covjek prema elektronu puta", 70 / 9.1093837e-31)
    print("Sunce prema covjeku puta", 1.9885e30 / 70)
    print("hrana dan prema ATP molekuli puta", 8.368e6 / 5e-20)
    print("Sunce sekunda prema hrani dan puta", 3.828e26 / 8.368e6)
    zapis = {"qp": 1, "mase_kg": mase, "energije_dzul": energije,
             "raspon_mase_redova": raspon_mase,
             "raspon_energije_redova": raspon_energije,
             "fali_jos": ["stanja svih 118",
                          "skala temperature",
                          "veliki prasak vremenska linija",
                          "skala pritiska i gustine"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("skala_mase_energije.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno skala_mase_energije.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()