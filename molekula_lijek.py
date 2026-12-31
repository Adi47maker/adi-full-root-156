# molekula_lijek.py qp=1
# aditivi prihrana medicina jak lijek molekula
# molekula je stablo: atomi kubiti, veze grane
# racun formule, nije medicinski savjet, bez 【entity-IBM¦canonical_name=IBM】 posla
import json
import hashlib
import re

SEED = 418

# element: masa, protoni elektroni, valentni elektroni
ELEMENTI = {
    "H": {"masa": 1.008, "elektroni": 1, "valentni": 1},
    "C": {"masa": 12.011, "elektroni": 6, "valentni": 4},
    "N": {"masa": 14.007, "elektroni": 7, "valentni": 5},
    "O": {"masa": 15.999, "elektroni": 8, "valentni": 6},
}

MOLEKULE = [
    ("prihrana", "glukoza", "C6H12O6"),
    ("aditiv", "limunska kiselina", "C6H8O7"),
    ("medicina", "aspirin", "C9H8O4"),
    ("jak lijek", "kofein", "C8H10N4O2"),
]

def parsiraj(formula):
    dijelovi = re.findall(r"([A-Z][a-z]?)(\d*)", formula)
    sastav = {}
    for element, broj in dijelovi:
        if element:
            sastav[element] = sastav.get(element, 0) + int(broj or 1)
    return sastav

def main():
    print("MOLEKULA LIJEK qp=1 seed", SEED)
    print("aditivi prihrana medicina jak lijek")
    rezultati = []
    for grana, ime, formula in MOLEKULE:
        sastav = parsiraj(formula)
        atoma = sum(sastav.values())
        masa = sum(ELEMENTI[e]["masa"] * n for e, n in sastav.items())
        elektroni = sum(ELEMENTI[e]["elektroni"] * n
                        for e, n in sastav.items())
        valentni = sum(ELEMENTI[e]["valentni"] * n
                        for e, n in sastav.items())
        # stepen nezasicenosti: C - H/2 + N/2 + 1
        c = sastav.get("C", 0)
        h = sastav.get("H", 0)
        n_azot = sastav.get("N", 0)
        nezasicenost = c - h / 2 + n_azot / 2 + 1
        print(grana, ime, formula)
        print("  sastav", sastav, "atoma", atoma)
        print("  molarna masa g/mol", round(masa, 3))
        print("  elektroni ukupno", elektroni,
              "valentni", valentni,
              "valentni parno", valentni % 2 == 0)
        print("  stepen nezasicenosti", nezasicenost,
              "prstenovi i duple veze zajedno")
        print("  vaga atoma najtezi element",
              max(sastav, key=lambda e: ELEMENTI[e]["masa"] * sastav[e]))
        rezultati.append({
            "grana": grana, "ime": ime, "formula": formula,
            "sastav": sastav, "atoma": atoma,
            "molarna_masa": round(masa, 3),
            "elektroni": elektroni, "valentni": valentni,
            "nezasicenost": nezasicenost,
        })
    print("POREDJENJE PO MASI")
    for r in sorted(rezultati, key=lambda x: -x["molarna_masa"]):
        print(r["ime"], r["formula"], "masa", r["molarna_masa"],
              "atoma", r["atoma"], "elektroni", r["elektroni"])
    zapis = {
        "qp": 1, "seed": SEED,
        "molekule": rezultati,
        "stanje": "RACUN_NIJE_MEDICINSKI_SAVJET",
    }
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("molekula_lijek.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno molekula_lijek.json sha256", zapis["sha256"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()