# skala_duzine.py qp=1
# skala duzine od Plancka do vidljivog svemira
import json
import hashlib
import math

SVJETLOSNA_GODINA = 9.4607304725808e15
PARSEK = 3.08567758149137e16

# ime, metri
DUZINE = [
    ("Planckova duzina", 1.616255e-35),
    ("proton precnik", 1.68e-15),
    ("jezgro Fe-56 precnik okvirno", 9e-15),
    ("atom vodika precnik", 1.06e-10),
    ("DNK sirina", 2e-9),
    ("virus okvirno", 1e-7),
    ("bakterija", 2e-6),
    ("celija ljudska", 2e-5),
    ("dlaka debljina", 7e-5),
    ("mrav", 0.005),
    ("covjek visina", 1.75),
    ("drvo", 20),
    ("zgrada 30 spratova", 100),
    ("planina Everest visina", 8849),
    ("grad Sarajevo sirina okvirno", 15000),
    ("Zemlja precnik", 12742000),
    ("Zemlja Mjesec udaljenost", 384400000),
    ("Sunce precnik", 1.3927e9),
    ("astronomska jedinica Zemlja Sunce", 1.495978707e11),
    ("Jupiter orbita precnik okvirno", 1.56e12),
    ("Suncev sistem do Neptuna precnik", 9e12),
    ("svjetlosna godina", SVJETLOSNA_GODINA),
    ("najbliza zvijezda Proxima", 4.2465 * SVJETLOSNA_GODINA),
    ("parsek", PARSEK),
    ("Mlijecni put precnik", 100000 * SVJETLOSNA_GODINA),
    ("Andromeda udaljenost", 2.537e6 * SVJETLOSNA_GODINA),
    ("Lokalna grupa precnik", 10e6 * SVJETLOSNA_GODINA),
    ("Virgo superjato precnik", 110e6 * SVJETLOSNA_GODINA),
    ("vidljivi svemir precnik", 93e9 * SVJETLOSNA_GODINA),
]

def main():
    print("SKALA DUZINE qp=1")
    print("tacaka", len(DUZINE))
    sortirano = sorted(DUZINE, key=lambda x: x[1])
    rezultati = []
    for ime, metri in sortirano:
        log = math.log10(metri)
        print(ime, "metri", metri, "log10", round(log, 2))
        rezultati.append({"ime": ime, "metri": metri, "log10": log})
    najmanje = sortirano[0]
    najvece = sortirano[-1]
    raspon = math.log10(najvece[1] / najmanje[1])
    print("najmanje", najmanje[0], najmanje[1])
    print("najvece", najvece[0], najvece[1])
    print("raspon redova velicine", round(raspon, 2))
    print("covjek log10", round(math.log10(1.75), 2),
          "sredina skale okvirno")
    print("atom prema covjeku puta", 1.75 / 1.06e-10)
    print("svemir prema covjeku puta",
          93e9 * SVJETLOSNA_GODINA / 1.75)
    print("DNK u jednoj celiji duzina oko 2 metra")
    print("svjetlost Zemlja Mjesec sekunde",
          384400000 / 299792458)
    print("svjetlost Zemlja Sunce minute",
          1.495978707e11 / 299792458 / 60)
    zapis = {"qp": 1, "duzine": rezultati,
             "raspon_redova": raspon,
             "fali_jos": ["stanja svih 118",
                          "tamna materija i tamna energija",
                          "skala mase i energije",
                          "skala temperature"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("skala_duzine.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno skala_duzine.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()