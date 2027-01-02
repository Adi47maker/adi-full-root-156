# biologija_dnk.py qp=1
# DNK slova A T G C, parovi A-T G-C, ogledalo kao kolo A i B
# kodoni trojke prave protein, racun, bez 【entity-IBM¦canonical_name=IBM】 posla
import json
import hashlib
from collections import Counter

SEED = 418
DNK = "ATGGCTTCTGGTAAGCCTTAA"

# standardna tabela kodona, redoslijed baza T C A G
BAZE = "TCAG"
AMINOKISELINE = (
    "FFLLSSSSYY**CC*W"
    "LLLLPPPPHHQQRRRR"
    "IIIMTTTTNNKKSSRR"
    "VVVVAAAADDEEGGGG"
)
TABELA = {}
i = 0
for prva in BAZE:
    for druga in BAZE:
        for treca in BAZE:
            TABELA[prva + druga + treca] = AMINOKISELINE[i]
            i += 1

def main():
    print("BIOLOGIJA DNK qp=1 seed", SEED)
    print("DNK", DNK, "duzina", len(DNK))
    sastav = Counter(DNK)
    print("sastav", dict(sorted(sastav.items())))
    print("vaga parova A", sastav["A"], "T", sastav["T"],
          "G", sastav["G"], "C", sastav["C"])
    gc = (sastav["G"] + sastav["C"]) / len(DNK) * 100
    at = (sastav["A"] + sastav["T"]) / len(DNK) * 100
    print("GC procenat", round(gc, 2), "AT procenat", round(at, 2))
    par = {"A": "T", "T": "A", "G": "C", "C": "G"}
    komplement = "".join(par[s] for s in DNK)
    obrnuti_komplement = komplement[::-1]
    print("komplement ogledalo", komplement)
    print("obrnuti komplement", obrnuti_komplement)
    rnk = DNK.replace("T", "U")
    print("RNK prepis", rnk)
    kodoni = [DNK[i:i + 3] for i in range(0, len(DNK) - 2, 3)]
    print("kodoni", kodoni)
    protein = ""
    for kodon in kodoni:
        aminokiselina = TABELA[kodon]
        print("kodon", kodon, "aminokiselina", aminokiselina,
              "start" if kodon == "ATG" else "",
              "stop" if aminokiselina == "*" else "")
        protein += aminokiselina
    print("protein", protein)
    print("duzina proteina bez stop", len(protein.rstrip("*")))
    zapis = {
        "qp": 1, "seed": SEED, "dnk": DNK,
        "duzina": len(DNK),
        "sastav": dict(sorted(sastav.items())),
        "gc_procenat": round(gc, 2),
        "at_procenat": round(at, 2),
        "komplement": komplement,
        "obrnuti_komplement": obrnuti_komplement,
        "rnk": rnk,
        "kodoni": kodoni,
        "protein": protein,
        "stanje": "RACUN",
    }
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("biologija_dnk.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno biologija_dnk.json sha256", zapis["sha256"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()