# stablo_balans_78.py qp=1
# korjen 78 svjetlo u sredini, kazna 3.0 balans
# dubina 16, bolesne 39, hologram slojevi oko svjetla
# snima stablo_78.json za buduce kolo, bez IBM posla, bez RU
import json
import heapq
import hashlib
from collections import defaultdict

SEED = 418
CIP = "ibm_kingston"
KORJEN = 78
KAZNA = 3.0

def main():
    print("STABLO BALANS 78 qp=1 seed", SEED)
    from qiskit_ibm_runtime import QiskitRuntimeService
    backend = QiskitRuntimeService().backend(CIP)
    print("cip", CIP, "kubita", backend.num_qubits,
          "korjen", KORJEN, "kazna", KAZNA)
    veze = [(int(a), int(b)) for a, b in backend.coupling_map.get_edges()]
    susjedi = defaultdict(set)
    for a, b in veze:
        susjedi[a].add(b)
        susjedi[b].add(a)
    with open("trampolina_418_ibm_kingston.json", encoding="utf-8") as f:
        t = json.load(f)
    jaki = {int(k): float(x) for k, x in t["jaki_kubiti"].items()}
    def jacina(k):
        return jaki.get(k, 0.0)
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
            nova = c + cijena_grane(cvor, s) + KAZNA
            if s not in cijena or nova < cijena[s]:
                cijena[s] = nova
                roditelj[s] = cvor
                dubina[s] = dubina[cvor] + 1
                heapq.heappush(hrpa, (nova, s))
    grane = [(roditelj[k], k) for k in roditelj if roditelj[k] is not None]
    zdrave = [(a, b) for a, b in grane if a in jaki and b in jaki]
    polu = [(a, b) for a, b in grane if (a in jaki) != (b in jaki)]
    bolesne = [(a, b) for a, b in grane if a not in jaki and b not in jaki]
    djeca = defaultdict(list)
    for dijete, rod in roditelj.items():
        if rod is not None:
            djeca[rod].append(dijete)
    listovi = sorted([k for k in roditelj if not djeca[k]])
    print("KORJEN noge", KORJEN, "jacina", jacina(KORJEN))
    print("uvezano", len(roditelj), "od", backend.num_qubits,
          "grana", len(grane),
          "stoje sami", backend.num_qubits - len(roditelj))
    print("najveca dubina", max(dubina.values()),
          "prosjecna dubina", round(sum(dubina.values()) / len(dubina), 2))
    print("GRANE zdrave", len(zdrave), "polubolesne", len(polu),
          "bolesne", len(bolesne))
    print("listovi plodovi", len(listovi), listovi)
    print("HOLOGRAM slojevi oko svjetla, korjen u sredini")
    slojevi = {}
    for d in range(max(dubina.values()) + 1):
        sloj = sorted([k for k in dubina if dubina[k] == d],
                      key=lambda x: -jacina(x))
        slojevi[str(d)] = sloj
        jaki_sloj = [k for k in sloj if k in jaki]
        slabi_sloj = [k for k in sloj if k not in jaki]
        print("sloj", d, "kubita", len(sloj),
              "jakih", len(jaki_sloj), "slabih", len(slabi_sloj))
        print("  jaki ", jaki_sloj)
        print("  slabi", slabi_sloj)
    print("BOLESNE GRANE lijek prvo ovdje")
    for a, b in sorted(bolesne, key=lambda x: dubina[x[1]]):
        print("grana", a, b, "dubina", dubina[b])
    zapis = {
        "qp": 1,
        "seed": SEED,
        "cip": CIP,
        "korjen": KORJEN,
        "kazna": KAZNA,
        "jacina_korjena": jacina(KORJEN),
        "uvezano": len(roditelj),
        "grana_broj": len(grane),
        "najveca_dubina": max(dubina.values()),
        "prosjecna_dubina": round(sum(dubina.values()) / len(dubina), 4),
        "zdrave": len(zdrave),
        "polubolesne": len(polu),
        "bolesne": len(bolesne),
        "roditelj": {str(k): v for k, v in sorted(roditelj.items())},
        "dubina": {str(k): v for k, v in sorted(dubina.items())},
        "grane": [list(g) for g in grane],
        "bolesne_grane": [list(g) for g in bolesne],
        "listovi": listovi,
        "slojevi": slojevi,
        "jaki": {str(k): v for k, v in sorted(jaki.items())},
    }
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("stablo_78.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno stablo_78.json sha256", zapis["sha256"])
    print("korjen noge, deblo trup, grane ruke, plodovi mjerenja")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()