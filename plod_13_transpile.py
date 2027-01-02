# plod_13_transpile.py qp=1
# FULL ROOT PLOD 13 TRANSPILE LOKALNO MAPA CIPA
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
from collections import deque

N = 156
SEED = 418

def roditelji_bfs(veze, pocetak, dozvoljeni):
    roditelj = {}
    daljina = {}
    daljina[pocetak] = 0
    red_cek = deque()
    red_cek.append(pocetak)
    vidjeni = set()
    vidjeni.add(pocetak)
    while red_cek:
        v = red_cek.popleft()
        for u in sorted(veze[v]):
            if u in dozvoljeni and u not in vidjeni:
                vidjeni.add(u)
                roditelj[u] = v
                daljina[u] = daljina[v] + 1
                red_cek.append(u)
    return roditelj, daljina

def sagradi_kolo(plod, edges):
    from qiskit import QuantumCircuit
    maska_list = plod["maska"]
    iste = plod["iste_veze"]
    iste_skup = set()
    for a, b in iste:
        iste_skup.add((a, b))
        iste_skup.add((b, a))
    veze = {}
    for i in range(N):
        veze[i] = []
    for a, b in edges:
        if (a, b) in iste_skup:
            continue
        veze[a].append(b)
        veze[b].append(a)
    qc = QuantumCircuit(N)
    for kolo in plod["kola"]:
        grana = []
        for sloj in kolo["slojevi"]:
            for v in sloj:
                grana.append(v)
        jak = kolo["jak_kubit"]
        roditelj, daljina = roditelji_bfs(veze, jak, set(grana))
        qc.h(jak)
        red_komandi = sorted(grana, key=lambda v: daljina[v])
        for v in red_komandi:
            if v == jak:
                continue
            qc.cx(roditelj[v], v)
    for a, b in iste:
        qc.cx(a, b)
    for v in range(N):
        if maska_list[v] == 1:
            qc.x(v)
    return qc

def main():
    print("FULL ROOT PLOD 13 TRANSPILE LOKALNO MAPA CIPA")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 13 TRANSPILE qp=1")
    pocetak_vrijeme = time.time()
    from qiskit.transpiler import CouplingMap
    from qiskit.transpiler.preset_passmanagers import (
        generate_preset_pass_manager)
    print("qiskit transpile uvezen")
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    backend = zapis_graf["backendi"][0]
    edges = []
    for e in backend["edges"]:
        edges.append((e[0], e[1]))
    print("cip veza", len(edges))
    with open("plod_13_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    qc = sagradi_kolo(plod, edges)
    print("SEGMENT PRIJE kapija", qc.size(),
          "dubina", qc.depth(),
          "operacije", dict(qc.count_ops()))
    coupling = CouplingMap(edges)
    zapisi_nivoa = []
    for nivo in [0, 1, 2, 3]:
        pm = generate_preset_pass_manager(
            optimization_level=nivo,
            coupling_map=coupling,
            basis_gates=["rz", "sx", "x", "ecr"],
            initial_layout=list(range(N)),
            seed_transpiler=SEED)
        qc_t = pm.run(qc)
        operacije = dict(qc_t.count_ops())
        print("SEGMENT NIVO", nivo,
              "kapija", qc_t.size(),
              "dubina", qc_t.depth(),
              "operacije", operacije,
              "swap", operacije.get("swap", 0))
        zapisi_nivoa.append({
            "nivo": nivo, "kapija": qc_t.size(),
            "dubina": qc_t.depth(),
            "operacije": operacije})
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "maska_broj": plod["maska_broj"],
             "seed": SEED,
             "prije": {"kapija": qc.size(),
                       "dubina": qc.depth(),
                       "operacije": dict(qc.count_ops())},
             "nivoi": zapisi_nivoa,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "kubit 146 po mjerenju tog dana",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_13_transpile.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_13_transpile.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()