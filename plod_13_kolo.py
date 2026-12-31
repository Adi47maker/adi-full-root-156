# plod_13_kolo.py qp=1
# FULL ROOT PLOD 13 KOLO QISKIT LOKALNO BEZ SLANJA
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
from collections import deque

N = 156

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

def main():
    print("FULL ROOT PLOD 13 KOLO QISKIT LOKALNO BEZ SLANJA")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 13 KOLO qp=1")
    pocetak_vrijeme = time.time()
    from qiskit import QuantumCircuit
    print("qiskit uvezen")
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    backend = zapis_graf["backendi"][0]
    edges = []
    for e in backend["edges"]:
        edges.append((e[0], e[1]))
    skup_veza = set()
    for a, b in edges:
        skup_veza.add((a, b))
        skup_veza.add((b, a))
    print("cip veza", len(edges))
    with open("plod_13_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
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
    kola_zapisi = []
    for kolo in plod["kola"]:
        grana = []
        for sloj in kolo["slojevi"]:
            for v in sloj:
                grana.append(v)
        jak = kolo["jak_kubit"]
        roditelj, daljina = roditelji_bfs(veze, jak, set(grana))
        grane_veze = []
        for u in sorted(roditelj.keys()):
            grane_veze.append([roditelj[u], u])
        sve_prave = True
        sve_razlicite = True
        for a, b in grane_veze:
            if (a, b) not in skup_veza:
                sve_prave = False
            if maska_list[a] == maska_list[b]:
                sve_razlicite = False
        qc = QuantumCircuit(N)
        qc.h(jak)
        red_komandi = sorted(grana, key=lambda v: daljina[v])
        for v in red_komandi:
            if v == jak:
                continue
            qc.cx(roditelj[v], v)
        for v in grana:
            if maska_list[v] == 1:
                qc.x(v)
        print("SEGMENT KOLO", kolo["kolo"],
              "jak kubit", jak,
              "kubita u grani", len(grana),
              "grana veza", len(grane_veze),
              "sve prave veze cipa", sve_prave,
              "sve razliciti bitovi", sve_razlicite)
        print("SEGMENT KOLO", kolo["kolo"],
              "kapija ukupno", qc.size(),
              "dubina", qc.depth(),
              "operacije", dict(qc.count_ops()))
        kola_zapisi.append({
            "kolo": kolo["kolo"], "jak_kubit": jak,
            "kubita": len(grana),
            "grane_veze": grane_veze,
            "sve_prave": sve_prave,
            "sve_razlicite": sve_razlicite,
            "kapija": qc.size(), "dubina": qc.depth(),
            "operacije": dict(qc.count_ops())})
    print("SEGMENT P grlo veze posebno", iste)
    for a, b in iste:
        print("P grlo", [a, b],
              "prava veza cipa", (a, b) in skup_veza,
              "bit", maska_list[a], maska_list[b])
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "maska_broj": plod["maska_broj"],
             "kola": kola_zapisi,
             "iste_veze_P": iste,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "kubit 146 po mjerenju tog dana",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_13_kolo.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_13_kolo.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()