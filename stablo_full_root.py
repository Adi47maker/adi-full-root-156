# stablo_full_root.py qp=1
# korjen noge, deblo trup, grane ruke, plodovi mjerenja
# hologram: svjetlo u sredini, slojevi oko svjetla po dubini
# mapa od backend servisa, bez 【entity-IBM¦canonical_name=IBM】 posla, bez RU
import json
from collections import defaultdict, deque

SEED = 418
CIP = "ibm_kingston"
KORJEN = 134

def main():
    print("STABLO FULL ROOT HOLOGRAM qp=1 seed", SEED)
    from qiskit_ibm_runtime import QiskitRuntimeService
    backend = QiskitRuntimeService().backend(CIP)
    print("cip", CIP, "kubita", backend.num_qubits)
    veze = [(int(a), int(b)) for a, b in backend.coupling_map.get_edges()]
    susjedi = defaultdict(set)
    for a, b in veze:
        susjedi[a].add(b)
        susjedi[b].add(a)
    print("veza u mapi", len(veze), "kubita u mapi", len(susjedi))
    with open("trampolina_418_ibm_kingston.json", encoding="utf-8") as f:
        t = json.load(f)
    jaki = {int(k): float(x) for k, x in t["jaki_kubiti"].items()}
    def jacina(k):
        return jaki.get(k, 0.0)
    # BFS iz korjena, jaki susjedi prvi, grana preko jakih
    roditelj = {KORJEN: None}
    dubina = {KORJEN: 0}
    red = deque([KORJEN])
    grane = []
    while red:
        cvor = red.popleft()
        for s in sorted(susjedi[cvor], key=lambda x: -jacina(x)):
            if s not in roditelj:
                roditelj[s] = cvor
                dubina[s] = dubina[cvor] + 1
                grane.append((cvor, s))
                red.append(s)
    print("KORJEN noge", KORJEN, "jacina", jacina(KORJEN))
    print("uvezano kubita", len(roditelj), "od", backend.num_qubits)
    print("grana stabla", len(grane))
    sami = [k for k in range(backend.num_qubits) if k not in roditelj]
    print("stoje sami", len(sami), sami)
    # djeca i listovi, ruke i plodovi
    djeca = defaultdict(list)
    for dijete, rod in roditelj.items():
        if rod is not None:
            djeca[rod].append(dijete)
    listovi = [k for k in roditelj if not djeca[k]]
    print("listovi plodovi", len(listovi), sorted(listovi))
    print("najveca dubina", max(dubina.values()))
    # hologram slojevi oko svjetla
    print("HOLOGRAM slojevi oko svjetla, korjen u sredini")
    for d in range(max(dubina.values()) + 1):
        sloj = sorted([k for k in dubina if dubina[k] == d],
                      key=lambda x: -jacina(x))
        jaki_sloj = [k for k in sloj if k in jaki]
        slabi_sloj = [k for k in sloj if k not in jaki]
        print("sloj", d, "kubita", len(sloj),
              "jakih", len(jaki_sloj), "slabih", len(slabi_sloj))
        print("  jaki ", jaki_sloj)
        print("  slabi", slabi_sloj)
    # bolesne grane u stablu
    zdrave = [(a, b) for a, b in grane if a in jaki and b in jaki]
    polu = [(a, b) for a, b in grane if (a in jaki) != (b in jaki)]
    bolesne = [(a, b) for a, b in grane if a not in jaki and b not in jaki]
    print("GRANE STABLA zdrave", len(zdrave),
          "polubolesne", len(polu), "bolesne", len(bolesne))
    print("BOLESNE GRANE lijek prvo ovdje")
    for a, b in bolesne:
        print("grana", a, b, "dubina", dubina[b])
    # svaki slabi ima roditelja hranitelja u stablu
    slabi = [k for k in roditelj if k not in jaki]
    print("slabi uvezani", len(slabi), "svaki ima roditelja u stablu")
    print("korjen noge, deblo trup centri, grane ruke, plodovi mjerenja")
    print("losi plodovi opadnu, iz njih novi korjen, dijete se cuva")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()