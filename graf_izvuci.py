# graf_izvuci.py qp=1
# linije coupling susjedi iz kingston fez skripti, bez 【entity-IBM¦canonical_name=IBM】
import json
import hashlib
import os
import re

FAJLOVI = [
    "adi_v142_kingston_xy4.py",
    "adi_v141_fez_xy4.py",
    "V433_FINAL2.py",
]

RIJECI = ["coupling", "susjedi", "backend",
          "kingston", "fez", "get_edges", "edges"]

def main():
    print("GRAF IZVUCI qp=1")
    rezultati = []
    for ime in FAJLOVI:
        print("FAJL", ime, "postoji", os.path.exists(ime))
        if not os.path.exists(ime):
            continue
        with open(ime, encoding="utf-8", errors="ignore") as f:
            linije = f.read().splitlines()
        print("linija ukupno", len(linije))
        pogodci = []
        for broj, linija in enumerate(linije, start=1):
            niska = linija.lower()
            if any(r in niska for r in RIJECI):
                cista = linija.strip()
                if len(cista) > 160:
                    cista = cista[:160] + "..."
                print(broj, cista)
                pogodci.append({"linija": broj, "tekst": cista})
        parovi = re.findall(r"\((\d{1,3})\s*,\s*(\d{1,3})\)",
                            "\n".join(linije))
        parovi_156 = [(int(a), int(b)) for a, b in parovi
                      if int(a) < 156 and int(b) < 156]
        print("parova oblika (a, b) u fajlu", len(parovi_156))
        print("prvih 10 parova", parovi_156[:10])
        rezultati.append({"ime": ime, "linija": len(linije),
                          "pogodci": pogodci,
                          "parova": len(parovi_156),
                          "prvih_10": parovi_156[:10]})
    print("AKO coupling dolazi od backend, graf nije zapisan")
    print("tada graf stize tek kad se spoji na IBM, bez RU")
    print("AKO parova ima mnogo, graf je zapisan kao lista")
    zapis = {"qp": 1, "rezultati": rezultati,
             "fali_jos": ["odluka graf uzivo ili zapisan",
                          "USB ili drugi disk",
                          "RU dolazak", "A B dokaz"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("graf_izvuci.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno graf_izvuci.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()