# plod_14_obilazak.py qp=1
# FULL ROOT PLOD 14 OBILAZAK NAJGORIH VEZA 121-120 111-112
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import heapq
import math
import time
from collections import deque

N = 156
IZBACEN = 146
NAJGORE = [[121, 120], [111, 112]]

def grane_od_veza(veze, kubiti):
    vidjeni = set()
    grane = []
    for pocetak in kubiti:
        if pocetak in vidjeni:
            continue
        grana = []
        red_cek = deque()
        red_cek.append(pocetak)
        vidjeni.add(pocetak)
        while red_cek:
            v = red_cek.popleft()
            grana.append(v)
            for u in veze[v]:
                if u not in vidjeni:
                    vidjeni.add(u)
                    red_cek.append(u)
        grane.append(sorted(grana))
    grane.sort(key=lambda g: -len(g))
    return grane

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
    return roditelj, koraci

def napravi_veze(edges, iste_skup, zabranjene):
    veze = {}
    for i in range(N):
        if i != IZBACEN:
            veze[i] = []
    for a, b in edges:
        if a == IZBACEN or b == IZBACEN:
            continue
        if (a, b) in iste_skup:
            continue
        if (a, b) in zabranjene:
            continue
        veze[a].append(b)
        veze[b].append(a)
    return veze

def mjeri_stablo(edges, iste, cz_mapa, readout, zabranjene_list):
    iste_skup = set()
    grlo = []
    for a, b in iste:
        iste_skup.add((a, b))
        iste_skup.add((b, a))
        grlo.append(a)
        grlo.append(b)
    zabranjene = set()
    for a, b in zabranjene_list:
        zabranjene.add((a, b))
        zabranjene.add((b, a))
    veze = napravi_veze(edges, iste_skup, zabranjene)
    kubiti_svi = [v for v in range(N) if v != IZBACEN]
    grane = grane_od_veza(veze, kubiti_svi)
    cz_log_ukupno = 0.0
    for a, b in iste:
        greska = cz_mapa[(a, b)]
        if greska < 1.0:
            cz_log_ukupno = cz_log_ukupno - math.log(1.0 - greska)
    zapisi_grana = []
    for redni in range(len(grane)):
        grana = grane[redni]
        kandidati = [v for v in grana
                      if v not in grlo and v in readout]
        jak = min(kandidati, key=lambda v: readout[v])
        roditelj, koraci = roditelji_dijkstra(
            veze, cz_mapa, jak, set(grana))
        cz_log = 0.0
        veze_sa_greskom = []
        for u in sorted(roditelj.keys()):
            a = roditelj[u]
            greska = cz_mapa[(a, u)]
            veze_sa_greskom.append([greska, a, u])
            if greska < 1.0:
                cz_log = cz_log - math.log(1.0 - greska)
        veze_sa_greskom.sort(reverse=True)
        cz_log_ukupno = cz_log_ukupno + cz_log
        zapisi_grana.append({
            "grana": redni, "velicina": len(grana),
            "jak_kubit": jak,
            "koraka_najvise": max(koraci.values()),
            "cz_log": cz_log,
            "najgore_veze": veze_sa_greskom[:3]})
    return cz_log_ukupno, zapisi_grana

def main():
    print("FULL ROOT PLOD 14 OBILAZAK NAJGORIH VEZA 121-120 111-112")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 OBILAZAK qp=1")
    pocetak_vrijeme = time.time()
    with open("plod_14_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    iste = plod["iste_veze"]
    print("iste veze grla", iste)
    with open("kalibracija_svjeza.json", encoding="utf-8") as f:
        kalibracija = json.load(f)
    cz_mapa = {}
    for kljuc, vrijednost in kalibracija["cz_greska"].items():
        dijelovi = str(kljuc).split("-")
        a = int(dijelovi[0])
        b = int(dijelovi[1])
        cz_mapa[(a, b)] = vrijednost
        cz_mapa[(b, a)] = vrijednost
    readout = {}
    for kljuc, vrijednost in kalibracija["kubiti"].items():
        if isinstance(vrijednost.get("readout"), (int, float)):
            readout[int(kljuc)] = vrijednost["readout"]
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    backend = zapis_graf["backendi"][0]
    edges = []
    for e in backend["edges"]:
        edges.append((e[0], e[1]))
    for a, b in NAJGORE:
        print("SEGMENT NAJGORA VEZA", a, b,
              "cz greska", cz_mapa[(a, b)])
        for v in [a, b]:
            susjedi = []
            for x, y in edges:
                if x == v and y != IZBACEN:
                    susjedi.append([cz_mapa[(x, y)], y])
                if y == v and x != IZBACEN:
                    susjedi.append([cz_mapa[(x, y)], x])
            susjedi.sort()
            print("SEGMENT SUSJEDI kubit", v,
                  "readout", readout.get(v),
                  "susjedi greska kubit", susjedi)
    slucajevi = [
        ("bez zabrane", []),
        ("zabranjena 121-120", [[121, 120]]),
        ("zabranjena 111-112", [[111, 112]]),
        ("zabranjene obje", [[121, 120], [111, 112]])]
    zapisi = []
    osnovni = None
    for ime, zabranjene_list in slucajevi:
        cz_log, grane = mjeri_stablo(
            edges, iste, cz_mapa, readout, zabranjene_list)
        if osnovni is None:
            osnovni = cz_log
        print("SEGMENT SLUCAJ", ime,
              "cz_log ukupno bez146", cz_log,
              "razlika prema osnovnom", cz_log - osnovni,
              "grane", [g["velicina"] for g in grane],
              "jaki", [g["jak_kubit"] for g in grane],
              "koraka", [g["koraka_najvise"] for g in grane])
        for g in grane:
            print("SEGMENT SLUCAJ", ime,
                  "grana", g["grana"],
                  "cz_log", g["cz_log"],
                  "najgore", g["najgore_veze"])
        zapisi.append({"ime": ime,
                       "zabranjene": zabranjene_list,
                       "cz_log_ukupno_bez146": cz_log,
                       "razlika_prema_osnovnom": cz_log - osnovni,
                       "grane": grane})
    najbolji = min(zapisi, key=lambda z: z["cz_log_ukupno_bez146"])
    print("SEGMENT ZAKLJUCAK najbolji slucaj", najbolji["ime"],
          "cz_log", najbolji["cz_log_ukupno_bez146"])
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "najgore_veze": NAJGORE,
             "slucajevi": zapisi,
             "najbolji_slucaj": najbolji["ime"],
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "kubit 146 po mjerenju tog dana",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_obilazak.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_obilazak.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()