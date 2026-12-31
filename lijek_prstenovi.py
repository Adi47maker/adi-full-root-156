# lijek_prstenovi.py qp=1
# lijek za sloj 1 i sloj 11, najslabiji prstenovi oko svjetla
# roditelj se bira po jacini, bolesna grana najskuplja
# mapa od backend servisa, bez 【entity-IBM¦canonical_name=IBM】 posla, bez RU
import json
import heapq
from collections import defaultdict, deque

SEED = 418
CIP = "ibm_kingston"
KORJEN = 78

def main():
    print("LIJEK PRSTENOVI qp=1 seed", SEED)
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
    def jacina(k):
        return jaki.get(k, 0.0)
    # BFS slojevi oko svjetla, za lijek prstenova
    dubina_bfs = {KORJEN: 0}
    red = deque([KORJEN])
    while red:
        cvor = red.popleft()
        for s in susjedi[cvor]:
            if s not in dubina_bfs:
                dubina_bfs[s] = dubina_bfs[cvor] + 1
                red.append(s)
    for sloj in (1, 11):
        slabi = sorted([k for k in dubina_bfs
                        if dubina_bfs[k] == sloj and k not in jaki])
        print("SLOJ", sloj, "slabi", len(slabi), slabi)
        for k in slabi:
            hranitelji = sorted([s for s in susjedi[k] if s in jaki],
                                 key=lambda x: -jacina(x))
            if hranitelji:
                print("slab", k, "hranitelji jaki", hranitelji,
                      "najjaci", hranitelji[0], jacina(hranitelji[0]))
            else:
                print("slab", k, "NEMA JAKOG SUSJEDA u cijeloj mapi",
                      "susjedi", sorted(susjedi[k]))
    # stablo po jacini: cijena grane bolesna 3, polu 1, zdrava 0,
    # plus dubina roditelja, Dijkstra iz korjena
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
            nova = c + cijena_grane(cvor, s) + 0.1
            if s not in cijena or nova < cijena[s]:
                cijena[s] = nova
                roditelj[s] = cvor
                dubina[s] = dubina[cvor] + 1
                heapq.heappush(hrpa, (nova, s))
    grane = [(roditelj[k], k) for k in roditelj if roditelj[k] is not None]
    zdrave = [(a, b) for a, b in grane if a in jaki and b in jaki]
    polu = [(a, b) for a, b in grane if (a in jaki) != (b in jaki)]
    bolesne = [(a, b) for a, b in grane if a not in jaki and b not in jaki]
    print("STABLO PO JACINI korjen", KORJEN)
    print("uvezano", len(roditelj), "grana", len(grane),
          "stoje sami", backend.num_qubits - len(roditelj))
    print("najveca dubina", max(dubina.values()),
          "prosjecna dubina", round(sum(dubina.values()) / len(dubina), 2))
    print("GRANE zdrave", len(zdrave), "polubolesne", len(polu),
          "bolesne", len(bolesne))
    print("BFS stablo bilo: dubina 16, prosjecna 9.22,",
          "zdrave 42, polu 70, bolesne 43")
    print("BOLESNE GRANE PO JACINI")
    for a, b in sorted(bolesne, key=lambda x: dubina[x[1]]):
        print("grana", a, b, "dubina", dubina[b])
    djeca = defaultdict(list)
    for dijete, rod in roditelj.items():
        if rod is not None:
            djeca[rod].append(dijete)
    listovi = sorted([k for k in roditelj if not djeca[k]])
    print("listovi plodovi", len(listovi), listovi)
    print("korjen noge, deblo trup, grane ruke, hologram oko svjetla")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()