# vaga_dubina_bolesne.py qp=1
# vaga: dubina naspram bolesnih grana, balans 0101 i 1010
# korjen 78 svjetlo u sredini, bez 【entity-IBM¦canonical_name=IBM】 posla, bez RU
import json
import heapq
from collections import defaultdict

SEED = 418
CIP = "ibm_kingston"
KORJEN = 78

def stablo(susjedi, jaki, kazna_dubine):
    def cijena_grane(a, b):
        if a in jaki and b in jaki:
            return 0.0
        if a in jaki or b in jaki:
            return 1.0
        return 3.0
    cijena = {KORJEN: 0.0}
    roditelj = {KORJEN: None}
    dubina = {KORJEN: 0}
    hrpa = [(0.0, KORJEN)]
    posjeceni = set()
    while hrpa:
        c, cvor = heapq.heappop(hrpa)
        if cvor in posjeceni:
            continue
        posjeceni.add(cvor)
        for s in susjedi[cvor]:
            if s in posjeceni:
                continue
            nova = c + cijena_grane(cvor, s) + kazna_dubine
            if s not in cijena or nova < cijena[s]:
                cijena[s] = nova
                roditelj[s] = cvor
                dubina[s] = dubina[cvor] + 1
                heapq.heappush(hrpa, (nova, s))
    grane = [(roditelj[k], k) for k in roditelj if roditelj[k] is not None]
    zdrave = sum(1 for a, b in grane if a in jaki and b in jaki)
    polu = sum(1 for a, b in grane if (a in jaki) != (b in jaki))
    bolesne = sum(1 for a, b in grane if a not in jaki and b not in jaki)
    return {
        "kazna": kazna_dubine,
        "uvezano": len(roditelj),
        "grana": len(grane),
        "dubina": max(dubina.values()),
        "prosjecna": sum(dubina.values()) / len(dubina),
        "zdrave": zdrave,
        "polu": polu,
        "bolesne": bolesne,
    }

def main():
    print("VAGA DUBINA BOLESNE qp=1 seed", SEED)
    from qiskit_ibm_runtime import QiskitRuntimeService
    backend = QiskitRuntimeService().backend(CIP)
    print("cip", CIP, "kubita", backend.num_qubits, "korjen", KORJEN)
    veze = [(int(a), int(b)) for a, b in backend.coupling_map.get_edges()]
    susjedi = defaultdict(set)
    for a, b in veze:
        susjedi[a].add(b)
        susjedi[b].add(a)
    with open("trampolina_418_ibm_kingston.json", encoding="utf-8") as f:
        t = json.load(f)
    jaki = {int(k): float(x) for k, x in t["jaki_kubiti"].items()}
    print("jaki", len(jaki), "veza u mapi", len(veze))
    print("BFS bilo: dubina 16 prosjecna 9.22 zdrave 42 polu 70 bolesne 43")
    rezultati = []
    for kazna in [0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0]:
        r = stablo(susjedi, jaki, kazna)
        # vaga cijena: bolesne najteze, polu srednje,
        # dubina i prosjecna dubina placaju duzinu ruke
        r["vaga"] = (r["bolesne"] * 3 + r["polu"]
                     + r["dubina"] * 2 + r["prosjecna"] * 5)
        rezultati.append(r)
        print("kazna", kazna, "dubina", r["dubina"],
              "prosjecna", round(r["prosjecna"], 2),
              "zdrave", r["zdrave"], "polu", r["polu"],
              "bolesne", r["bolesne"],
              "vaga", round(r["vaga"], 2),
              "uvezano", r["uvezano"], "grana", r["grana"])
    najbolji = min(rezultati, key=lambda r: r["vaga"])
    print("BALANS najbolja vaga kazna", najbolji["kazna"],
          "dubina", najbolji["dubina"],
          "prosjecna", round(najbolji["prosjecna"], 2),
          "zdrave", najbolji["zdrave"], "polu", najbolji["polu"],
          "bolesne", najbolji["bolesne"],
          "vaga", round(najbolji["vaga"], 2))
    print("najmanje bolesne",
          min(r["bolesne"] for r in rezultati),
          "najplica dubina",
          min(r["dubina"] for r in rezultati))
    print("korjen noge, deblo trup, grane ruke, hologram oko svjetla")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()