# plod_13_stablo.py qp=1
# FULL ROOT PLOD 13 STABLO PO ZDRAVLJU DIJKSTRA
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import heapq
import math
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

def roditelji_dijkstra(veze, cz_mapa, pocetak, dozvoljeni):
    tezina = {}
    roditelj = {}
    koraci = {}
    tezina[pocetak] = 0.0
    koraci[pocetak] = 0
    gomila = []
    heapq.heappush(gomila, (0.0, pocetak))
    vidjeni = set()
    while gomila:
        t, v = heapq.heappop(gomila)
        if v in vidjeni:
            continue
        vidjeni.add(v)
        for u in sorted(veze[v]):
            if u not in dozvoljeni or u in vidjeni:
                continue
            greska = cz_mapa[(v, u)]
            if greska >= 1.0:
                cijena = 100.0
            else:
                cijena = -math.log(1.0 - greska)
            nova = t + cijena
            if u not in tezina or nova < tezina[u]:
                tezina[u] = nova
                roditelj[u] = v
                koraci[u] = koraci[v] + 1
                heapq.heappush(gomila, (nova, u))
    return roditelj, koraci, tezina

def mjeri_stablo(ime, veze_stabla, cz_mapa):
    proizvod = 1.0
    zbir = 0.0
    mrtve = 0
    velike = 0
    for a, b in veze_stabla:
        greska = cz_mapa[(a, b)]
        zbir = zbir + greska
        if greska >= 1.0:
            mrtve = mrtve + 1
            proizvod = 0.0
        else:
            proizvod = proizvod * (1.0 - greska)
        if greska >= 0.1:
            velike = velike + 1
    print("SEGMENT", ime,
          "veza", len(veze_stabla),
          "cz zbir", round(zbir, 6),
          "mrtve veze", mrtve,
          "velike veze", velike,
          "prezivljavanje cz", round(proizvod, 6),
          "posto", round(proizvod * 100, 3))
    return {"veza": len(veze_stabla), "cz_zbir": zbir,
            "mrtve": mrtve, "velike": velike,
            "prezivljavanje": proizvod}

def main():
    print("FULL ROOT PLOD 13 STABLO PO ZDRAVLJU DIJKSTRA")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 13 STABLO qp=1")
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
    for kolo in plod["kola"]:
        grana = []
        for sloj in kolo["slojevi"]:
            for v in sloj:
                grana.append(v)
        jak = kolo["jak_kubit"]
        ime = "A" if kolo["kolo"] == 0 else "B"
        roditelj_b, daljina_b = roditelji_bfs(
            veze, jak, set(grana))
        veze_b = []
        for u in sorted(roditelj_b.keys()):
            veze_b.append([roditelj_b[u], u])
        print("SEGMENT", ime, "jak kubit", jak,
              "kubita", len(grana))
        mjera_b = mjeri_stablo(ime + " BFS", veze_b, cz_mapa)
        roditelj_d, koraci_d, tezina_d = roditelji_dijkstra(
            veze, cz_mapa, jak, set(grana))
        veze_d = []
        for u in sorted(roditelj_d.keys()):
            veze_d.append([roditelj_d[u], u])
        mjera_d = mjeri_stablo(ime + " DIJKSTRA", veze_d, cz_mapa)
        print("SEGMENT", ime,
              "dijkstra dosegnutih kubita", len(koraci_d),
              "od", len(grana),
              "najvise koraka", max(koraci_d.values()),
              "bfs najvise koraka", max(daljina_b.values()))
        poredak_d = sorted(veze_d,
                           key=lambda e: -cz_mapa[(e[0], e[1])])
        print("SEGMENT", ime, "dijkstra najgore veze 10")
        for a, b in poredak_d[:10]:
            print("SEGMENT", ime, "veza", [a, b],
                  "cz greska", round(cz_mapa[(a, b)], 6))
        zapisi.append({"ime": ime, "jak_kubit": jak,
                       "bfs": mjera_b,
                       "dijkstra": mjera_d,
                       "dijkstra_veze": veze_d,
                       "dijkstra_koraci": {str(k): v for k, v
                                           in koraci_d.items()}})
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
    with open("plod_13_stablo.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_13_stablo.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()