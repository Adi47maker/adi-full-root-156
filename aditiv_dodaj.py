# aditiv_dodaj.py qp=1
# limunska kiselina C6H8O7: struktura grupe pKa krug
# racun, nije medicinski savjet, bez 【entity-IBM¦canonical_name=IBM】 posla
import json
import hashlib

SEED = 418

def main():
    print("ADITIV DODAJ qp=1 seed", SEED)
    print("limunska kiselina C6H8O7")
    sastav = {"C": 6, "H": 8, "O": 7}
    print("sastav", sastav, "atoma", sum(sastav.values()))
    # funkcionalne grupe poznate strukture
    grupe = {
        "karboksilna COOH": 3,
        "hidroksilna OH": 1,
    }
    print("funkcionalne grupe", grupe)
    # provjera atoma iz grupa: 3x COOH = C3 H3 O6, 1x OH = O1 H1
    # ostatak skeleta C3 H4
    iz_grupa = {"C": 3, "H": 3 + 1, "O": 6 + 1}
    ostatak = {e: sastav[e] - iz_grupa.get(e, 0) for e in sastav}
    print("atomi iz grupa", iz_grupa)
    print("ostatak skeleta", ostatak)
    print("provjera zbir",
          {e: iz_grupa.get(e, 0) + ostatak[e] for e in sastav},
          "jednako formuli",
          all(iz_grupa.get(e, 0) + ostatak[e] == sastav[e]
              for e in sastav))
    pka = [3.13, 4.76, 6.40]
    print("pKa tri stepena", pka)
    for i, vrijednost in enumerate(pka, 1):
        print("stepen", i, "pKa", vrijednost,
              "COOH grupa", i, "pusta vodik")
    print("KRUG U CELIJI Krebsov ciklus, citrat je clan kruga")
    krug = ["citrat", "izocitrat", "alfa-ketoglutarat",
            "sukcinil-CoA", "sukcinat", "fumarat",
            "malat", "oksaloacetat", "citrat"]
    for i in range(len(krug) - 1):
        print("korak", i + 1, krug[i], "->", krug[i + 1])
    print("krug zatvoren", krug[0] == krug[-1],
          "koraka", len(krug) - 1)
    print("STA JOS FALI ZA CIJELU SLIKU")
    fali = [
        "doza kolicina",
        "voda i rastvorljivost u tom trenutku",
        "stanje tijela i ostali minerali",
        "interakcije sa drugim molekulama",
        "mjerenje poslije, ne obecanje prije",
    ]
    for stavka in fali:
        print("fali", stavka)
    zapis = {
        "qp": 1, "seed": SEED,
        "aditiv": "limunska kiselina",
        "formula": "C6H8O7",
        "sastav": sastav,
        "grupe": grupe,
        "pka": pka,
        "krug": krug,
        "fali": fali,
        "stanje": "RACUN_NIJE_MEDICINSKI_SAVJET",
    }
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("aditiv_dodaj.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno aditiv_dodaj.json sha256", zapis["sha256"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()