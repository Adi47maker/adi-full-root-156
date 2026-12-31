# plod_13_losi.py qp=1
# FULL ROOT PLOD 13 LOSI KUBITI I VEZE IMENOVANI
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
from collections import deque

N = 156
KUBIT_PAZI = 146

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
    print("FULL ROOT PLOD 13 LOSI KUBITI I VEZE IMENOVANI")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 13 LOSI qp=1")
    pocetak_vrijeme = time.time()
    with open("kalibracija_svjeza.json", encoding="utf-8") as f:
        kalibracija = json.load(f)
    cz_mapa = {}
    for kljuc, vrijednost in kalibracija["cz_greska"].items():
        dijelovi = str(kljuc).split("-")
        a = int(dijelovi[0])
        b = int(dijelovi[1])
        cz_mapa[(a, b)] = vrijednost
        cz_mapa[(b, a)] = vrijednost
    print("cz veza procitano", len(cz_mapa) // 2)
    readout = {}
    for kljuc, vrijednost in kalibracija["kubiti"].items():
        if isinstance(vrijednost.get("readout"), (int, float)):
            readout[int(kljuc)] = vrijednost["readout"]
    print("kubit 146 readout", readout.get(KUBIT_PAZI))
    print("SEGMENT 146 sve cz veze koje diraju 146")
    for (a, b), vrijednost in sorted(cz_mapa.items()):
        if a == KUBIT_PAZI:
            print("veza", [a, b], "cz greska", vrijednost,
                  "readout susjeda", readout.get(b))
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    backend = zapis_graf["backendi"][0]
    edges = []
    for e in backend["edges"]:
        edges.append((e[0], e[1]))
    with open("plod_13_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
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
    zapisi = []
    sve_veze_kola = []
    for kolo in plod["kola"]:
        grana = []
        for sloj in kolo["slojevi"]:
            for v in sloj:
                grana.append(v)
        jak = kolo["jak_kubit"]
        roditelj, daljina = roditelji_bfs(veze, jak, set(grana))
        veze_grane = []
        for u in sorted(roditelj.keys()):
            veze_grane.append([roditelj[u], u])
            sve_veze_kola.append([roditelj[u], u])
        ime = "A" if kolo["kolo"] == 0 else "B"
        poredak = sorted(veze_grane,
                         key=lambda e: -cz_mapa[(e[0], e[1])])
        print("SEGMENT", ime, "najgore cz veze 15")
        for a, b in poredak[:15]:
            print("SEGMENT", ime, "veza", [a, b],
                  "cz greska", round(cz_mapa[(a, b)], 6))
        velike = []
        for a, b in veze_grane:
            if cz_mapa[(a, b)] >= 0.1:
                velike.append([a, b, cz_mapa[(a, b)]])
        print("SEGMENT", ime,
              "veza sa cz 0.1 i vise", len(velike))
        for zapis_velike in velike:
            print("SEGMENT", ime, "velika veza",
                  zapis_velike[0], zapis_velike[1],
                  round(zapis_velike[2], 6))
        zapisi.append({"ime": ime,
                       "najgore_cz": [[a, b, cz_mapa[(a, b)]]
                                      for a, b in poredak[:15]],
                       "velike_cz": velike})
    for a, b in iste:
        sve_veze_kola.append([a, b])
        print("SEGMENT P grlo veza", [a, b],
              "cz greska", round(cz_mapa[(a, b)], 6))
    poredak_f = sorted(sve_veze_kola,
                       key=lambda e: -cz_mapa[(e[0], e[1])])
    print("SEGMENT F najgore cz veze 15")
    for a, b in poredak_f[:15]:
        print("SEGMENT F veza", [a, b],
              "cz greska", round(cz_mapa[(a, b)], 6))
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "maska_broj": plod["maska_broj"],
             "grane": zapisi,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "kubit 146 po mjerenju tog dana",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_13_losi.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_13_losi.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()