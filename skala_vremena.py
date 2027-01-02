# skala_vremena.py qp=1
# skala vremena od Plancka do starosti svemira
import json
import hashlib
import math

GODINA = 365.25 * 24 * 3600

# ime, sekunde
VREMENA = [
    ("Planckovo vrijeme", 5.391247e-44),
    ("svjetlost preko protona", 2.8e-24),
    ("W bozon zivot", 3e-25),
    ("top kvark zivot", 5e-25),
    ("svjetlost preko atoma", 3.3e-19),
    ("elektron krug u atomu okvirno", 1.5e-16),
    ("molekula vibracija", 1e-14),
    ("svjetlost 1 mm", 3.3356e-12),
    ("procesor takt 3 GHz", 3.33e-10),
    ("svjetlost 1 metar", 3.3356e-9),
    ("mion zivot", 2.197e-6),
    ("zvuk 1 metar", 0.0029),
    ("treptaj oka", 0.1),
    ("otkucaj srca", 0.857),
    ("sekunda", 1),
    ("minuta", 60),
    ("sat", 3600),
    ("dan", 86400),
    ("godina", GODINA),
    ("ljudski zivot 80 godina", 80 * GODINA),
    ("C-14 poluvrijeme 5730 godina", 5730 * GODINA),
    ("ledeno doba ciklus 100000 godina", 100000 * GODINA),
    ("Homo sapiens 300000 godina", 300000 * GODINA),
    ("dinosaurusi izumrli 66 miliona godina", 66e6 * GODINA),
    ("Zemlja 4.54 milijarde godina", 4.54e9 * GODINA),
    ("Sunce zivot 10 milijardi godina", 10e9 * GODINA),
    ("svemir starost 13.787 milijardi godina", 13.787e9 * GODINA),
    ("proton zivot donja granica godina", 1e34 * GODINA),
]

def main():
    print("SKALA VREMENA qp=1")
    print("tacaka", len(VREMENA))
    sortirano = sorted(VREMENA, key=lambda x: x[1])
    rezultati = []
    for ime, sekunde in sortirano:
        log = math.log10(sekunde)
        print(ime, "sekunde", sekunde, "log10", round(log, 2))
        rezultati.append({"ime": ime, "sekunde": sekunde,
                          "log10": log})
    najmanje = sortirano[0]
    najvece = sortirano[-1]
    raspon = math.log10(najvece[1] / najmanje[1])
    print("najmanje", najmanje[0], najmanje[1])
    print("najvece", najvece[0], najvece[1])
    print("raspon redova velicine", round(raspon, 2))
    svemir = 13.787e9 * GODINA
    print("svemir sekunde", svemir, "log10", round(math.log10(svemir), 2))
    print("Planck do svemira redova",
          round(math.log10(svemir / 5.391247e-44), 2))
    print("srce otkucaja u zivotu 80 godina",
          round(80 * GODINA / 0.857))
    print("sekundi u godini", GODINA)
    zapis = {"qp": 1, "vremena": rezultati,
             "raspon_redova": raspon,
             "fali_jos": ["stanja svih 118",
                          "skala duzine od Plancka do svemira",
                          "tamna materija i tamna energija",
                          "skala mase i energije"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("skala_vremena.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno skala_vremena.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()