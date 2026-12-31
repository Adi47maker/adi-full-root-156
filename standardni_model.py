# standardni_model.py qp=1
# 6 kvarkova 6 leptona 5 bozona ukupno 17
import json
import hashlib
from fractions import Fraction

# ime, vrsta, generacija, naboj, masa MeV, spin
CESTICE = [
    ("u up", "kvark", 1, Fraction(2, 3), 2.2, "1/2"),
    ("d down", "kvark", 1, Fraction(-1, 3), 4.7, "1/2"),
    ("c charm", "kvark", 2, Fraction(2, 3), 1270, "1/2"),
    ("s strange", "kvark", 2, Fraction(-1, 3), 93, "1/2"),
    ("t top", "kvark", 3, Fraction(2, 3), 172760, "1/2"),
    ("b bottom", "kvark", 3, Fraction(-1, 3), 4180, "1/2"),
    ("elektron", "lepton", 1, Fraction(-1), 0.511, "1/2"),
    ("elektronski neutrino", "lepton", 1, Fraction(0), 0.0, "1/2"),
    ("mion", "lepton", 2, Fraction(-1), 105.66, "1/2"),
    ("mionski neutrino", "lepton", 2, Fraction(0), 0.0, "1/2"),
    ("tau", "lepton", 3, Fraction(-1), 1776.86, "1/2"),
    ("tau neutrino", "lepton", 3, Fraction(0), 0.0, "1/2"),
    ("gluon", "bozon", 0, Fraction(0), 0, "1"),
    ("foton", "bozon", 0, Fraction(0), 0, "1"),
    ("Z", "bozon", 0, Fraction(0), 91188, "1"),
    ("W", "bozon", 0, Fraction(1), 80377, "1"),
    ("Higgs", "bozon", 0, Fraction(0), 125250, "0"),
]

def main():
    print("STANDARDNI MODEL qp=1")
    print("cestica ukupno", len(CESTICE))
    kvarkovi = [c for c in CESTICE if c[1] == "kvark"]
    leptoni = [c for c in CESTICE if c[1] == "lepton"]
    bozoni = [c for c in CESTICE if c[1] == "bozon"]
    print("kvarkova", len(kvarkovi),
          "leptona", len(leptoni),
          "bozona", len(bozoni))
    assert len(kvarkovi) == 6
    assert len(leptoni) == 6
    assert len(bozoni) == 5
    assert len(CESTICE) == 17
    print("6 + 6 + 5 = 17 True")
    for ime, vrsta, generacija, naboj, masa, spin in CESTICE:
        print(ime, vrsta, "generacija", generacija,
              "naboj", naboj, "masa MeV", masa, "spin", spin)
    print("GENERACIJE MATERIJE")
    for generacija in [1, 2, 3]:
        clanovi = [c[0] for c in CESTICE if c[2] == generacija]
        print("generacija", generacija, clanovi)
    print("prva generacija pravi obicnu materiju")
    print("u d elektron neutrino, proton neutron atom")
    print("FERMIONI I BOZONI")
    fermioni = [c for c in CESTICE if c[5] == "1/2"]
    print("fermiona spin 1/2", len(fermioni))
    print("bozona spin 1 ili 0", len(CESTICE) - len(fermioni))
    najteza = max(CESTICE, key=lambda c: c[4])
    print("najteza cestica", najteza[0], najteza[4], "MeV")
    print("W naboj +1 ili -1, u tabeli +1")
    print("graviton nije u standardnom modelu")
    print("tamna materija nije u standardnom modelu")
    zapis = {"qp": 1,
             "cestice": [{"ime": i, "vrsta": v, "generacija": g,
                          "naboj": str(n), "masa_mev": m, "spin": s}
                         for i, v, g, n, m, s in CESTICE],
             "ukupno": 17, "kvarkova": 6,
             "leptona": 6, "bozona": 5,
             "fali_jos": ["stanja svih 118",
                          "skala vremena od Plancka do svemira",
                          "skala duzine od Plancka do svemira",
                          "tamna materija i tamna energija"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("standardni_model.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno standardni_model.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()