# skala_pritiska_gustine.py qp=1
# pritisak paskal i gustina kg po kubnom metru
import json
import hashlib
import math

PRITISCI = [
    ("medjuzvjezdani gas okvirno", 1e-15),
    ("najbolji vakuum laboratorija", 1e-10),
    ("Mjesec povrsina okvirno", 3e-10),
    ("Mars atmosfera", 600),
    ("zrak na moru 1 atmosfera", 101325),
    ("krvni pritisak visak okvirno", 16000),
    ("guma auta", 220000),
    ("voda 10 metara dubine visak", 98100),
    ("Marijanska brazda dno", 1.086e8),
    ("hidraulicna presa okvirno", 1e8),
    ("dijamant nakovanj laboratorija", 3e11),
    ("Zemlja centar", 3.6e11),
    ("Sunce centar", 2.65e16),
    ("bijeli patuljak centar okvirno", 1e22),
    ("neutronska zvijezda centar okvirno", 1e34),
    ("Planckov pritisak", 4.63309e113),
]

GUSTINE = [
    ("svemir prosjecna kriticna", 8.5e-27),
    ("medjuzvjezdani gas", 1e-21),
    ("zrak", 1.225),
    ("led", 917),
    ("voda", 1000),
    ("tijelo covjeka okvirno", 985),
    ("aluminij", 2700),
    ("zeljezo", 7874),
    ("olovo", 11340),
    ("zlato", 19300),
    ("osmij najgusci element", 22590),
    ("Zemlja prosjecna", 5514),
    ("Zemlja centar", 13000),
    ("Sunce prosjecna", 1408),
    ("Sunce centar", 150000),
    ("bijeli patuljak", 1e9),
    ("jezgro atoma", 2.3e17),
    ("neutronska zvijezda", 4e17),
    ("Planckova gustina", 5.155e96),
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
    print("SKALA PRITISKA GUSTINE qp=1")
    pritisci, raspon_p = ispisi("PRITISAK", PRITISCI, "Pa")
    gustine, raspon_g = ispisi("GUSTINA", GUSTINE, "kg/m3")
    print("atmosfera u paskalima 101325")
    print("Zemlja centar prema atmosferi puta",
          round(3.6e11 / 101325))
    print("Sunce centar prema atmosferi puta",
          2.65e16 / 101325)
    print("neutronska zvijezda kasikica cm3 masa kg",
          4e17 * 1e-6)
    print("jezgro atoma prema vodi puta",
          2.3e17 / 1000)
    zapis = {"qp": 1, "pritisci_pa": pritisci,
             "gustine_kg_m3": gustine,
             "raspon_pritiska_redova": raspon_p,
             "raspon_gustine_redova": raspon_g,
             "fali_jos": ["stanja svih 118",
                          "zivot zvijezde od oblaka do ostatka",
                          "zivot Zemlje geoloska skala",
                          "skala brzine"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("skala_pritiska_gustine.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno skala_pritiska_gustine.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()