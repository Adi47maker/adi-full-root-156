# plod_13_puno.py qp=1
# FULL ROOT PLOD 13 PUNO KOLO F A B P PI LOKALNO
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
    print("FULL ROOT PLOD 13 PUNO KOLO F A B P PI LOKALNO")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 13 PUNO qp=1")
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
    qc = QuantumCircuit(N)
    sve_veze_kola = []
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
            sve_veze_kola.append([roditelj[v], v])
        print("SEGMENT GRANA", kolo["kolo"],
              "jak kubit", jak,
              "kubita", len(grana),
              "cx u grani", len(grana) - 1)
    print("SEGMENT P grlo prelazak redom")
    for a, b in iste:
        qc.cx(a, b)
        sve_veze_kola.append([a, b])
        print("P grlo cx", [a, b],
              "prava veza cipa", (a, b) in skup_veza,
              "bit", maska_list[a], maska_list[b])
    for v in range(N):
        if maska_list[v] == 1:
            qc.x(v)
    sve_prave = True
    for a, b in sve_veze_kola:
        if (a, b) not in skup_veza:
            sve_prave = False
    print("SEGMENT F puno kolo kubita", N,
          "cx ukupno", len(sve_veze_kola),
          "sve prave veze cipa", sve_prave)
    print("SEGMENT F kapija ukupno", qc.size(),
          "dubina", qc.depth(),
          "operacije", dict(qc.count_ops()))
    print("SEGMENT F vaga nula", maska_list.count(0),
          "jedan", maska_list.count(1))
    red_pi = list(reversed(sve_veze_kola))
    print("SEGMENT Pi obrnuti red cx prvih 10", red_pi[:10])
    print("SEGMENT Pi obrnuti red cx zadnjih 10", red_pi[-10:])
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "maska_broj": plod["maska_broj"],
             "veze_kola_F": sve_veze_kola,
             "veze_kola_Pi": red_pi,
             "iste_veze_P": iste,
             "kapija": qc.size(), "dubina": qc.depth(),
             "operacije": dict(qc.count_ops()),
             "sve_prave": sve_prave,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "kubit 146 po mjerenju tog dana",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_13_puno.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_13_puno.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()