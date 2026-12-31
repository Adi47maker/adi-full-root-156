# korjen_mjerenje.py qp=1
# svaki kubit proba biti korjen svjetlo, bira se po mjerenju
# najplice stablo, najmanje bolesnih grana, jak u sredini
# mapa od backend servisa, bez 【entity-IBM¦canonical_name=IBM】 posla, bez RU
import json
from collections import defaultdict, deque

SEED = 418
CIP = "ibm_kingston"

def stablo(korjen, susjedi, jaki):
    def jacina(k):
        return jaki.get(k, 0.0)
    roditelj = {korjen: None}
    dubina = {korjen: 0}
    red = deque([korjen])
    grane = []
    while red:
        cvor = red.popleft()
        for s in sorted(susjedi[cvor], key=lambda x: -jacina(x)):
            if s not in roditelj:
                roditelj[s] = cvor
                dubina[s] = dubina[cvor] + 1
                grane.append((cvor, s))
                red.append(s)
    zdrave = sum(1 for a, b in grane if a in jaki and b in jaki)
    polu = sum(1 for a, b in grane if (a in jaki) != (b in jaki))
    bolesne = sum(1 for a, b in grane if a not in jaki and b not in jaki)
    return {
        "korjen": korjen,
        "jacina": jacina(korjen),
        "uvezano": len(roditelj),
        "grana": len(grane),
        "dubina": max(dubina.values()),
        "prosjecna_dubina": sum(dubina.values()) / len(dubina),
        "zdrave": zdrave,
        "polu": polu,
        "bolesne": bolesne,
    }

def main():
    print("KORJEN MJERENJE qp=1 seed", SEED)
    from qiskit_ibm_runtime import QiskitRuntimeService
    backend = QiskitRuntimeService().backend(CIP)
    print("cip", CIP, "kubita", backend.num_qubits)
    veze = [(int(a), int(b)) for a, b in backend.coupling_map.get_edges()]
    susjedi = defaultdict(set)
    for a, b in veze:
        susjedi[a].add(b)
        susjedi[b].add(a)
    with open("trampolina_418_ibm_kingston.json", encoding="utf-8") as f:
        t = json.load(f)
    jaki = {int(k): float(x) for k, x in t["jaki_kubiti"].items()}
    print("jaki", len(jaki), "veza u mapi", len(veze))
    rezultati = []
    for korjen in range(backend.num_qubits):
        r = stablo(korjen, susjedi, jaki)
        # cijena: dubina najteza, bolesne grane, polu pola,
        # jacina korjena olaksava, manja cijena bolji korjen
        r["cijena"] = (r["dubina"] * 10 + r["prosjecna_dubina"] * 2
                       + r["bolesne"] * 3 + r["polu"]
                       - r["jacina"] * 20)
        rezultati.append(r)
    rezultati.sort(key=lambda r: r["cijena"])
    print("NAJBOLJI KORJENI PO MJERENJU 10")
    for r in rezultati[:10]:
        print("korjen", r["korjen"], "cijena", round(r["cijena"], 2),
              "jacina", r["jacina"], "dubina", r["dubina"],
              "prosjecna", round(r["prosjecna_dubina"], 2),
              "zdrave", r["zdrave"], "polu", r["polu"],
              "bolesne", r["bolesne"],
              "uvezano", r["uvezano"], "grana", r["grana"])
    print("KORJEN 134 ISTIM MJERILOM")
    for r in rezultati:
        if r["korjen"] == 134:
            print("korjen", r["korjen"], "cijena", round(r["cijena"], 2),
                  "jacina", r["jacina"], "dubina", r["dubina"],
                  "prosjecna", round(r["prosjecna_dubina"], 2),
                  "zdrave", r["zdrave"], "polu", r["polu"],
                  "bolesne", r["bolesne"],
                  "mjesto", rezultati.index(r) + 1, "od", len(rezultati))
    print("NAJPLICE STABLO")
    for r in sorted(rezultati, key=lambda x: (x["dubina"], x["cijena"]))[:5]:
        print("korjen", r["korjen"], "dubina", r["dubina"],
              "jacina", r["jacina"], "bolesne", r["bolesne"],
              "cijena", round(r["cijena"], 2))
    print("NAJMANJE BOLESNIH GRANA")
    for r in sorted(rezultati, key=lambda x: (x["bolesne"], x["cijena"]))[:5]:
        print("korjen", r["korjen"], "bolesne", r["bolesne"],
              "dubina", r["dubina"], "jacina", r["jacina"],
              "cijena", round(r["cijena"], 2))
    print("korjen noge, deblo trup, grane ruke, hologram oko svjetla")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()