# maske_fino.py qp=1
# FULL ROOT MASKE FINO MJERILO PUNA PRECIZNOST
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import heapq
import math
import time
from collections import deque

N = 156
IZBACEN = 146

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

def main():
    print("FULL ROOT MASKE FINO MJERILO PUNA PRECIZNOST")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("MASKE FINO qp=1")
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
    readout = {}
    for kljuc, vrijednost in kalibracija["kubiti"].items():
        if isinstance(vrijednost.get("readout"), (int, float)):
            readout[int(kljuc)] = vrijednost["readout"]
    kubiti_svi = []
    for v in range(N):
        if v != IZBACEN:
            kubiti_svi.append(v)
    print("cz veza", len(cz_mapa) // 2,
          "kubita bez 146", len(kubiti_svi))
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    backend = zapis_graf["backendi"][0]
    edges = []
    for e in backend["edges"]:
        edges.append((e[0], e[1]))
    with open("maska_master_172.json", encoding="utf-8") as f:
        master = json.load(f)
    maske = master["maske"]
    print("maski na vrhu", len(maske))
    zapisi = []
    for zapis_maske in maske:
        broj = zapis_maske["broj"]
        iste = zapis_maske["iste_veze"]
        iste_skup = set()
        grlo = []
        for a, b in iste:
            iste_skup.add((a, b))
            iste_skup.add((b, a))
            grlo.append(a)
            grlo.append(b)
        veze = {}
        for i in kubiti_svi:
            veze[i] = []
        for a, b in edges:
            if a == IZBACEN or b == IZBACEN:
                continue
            if (a, b) in iste_skup:
                continue
            veze[a].append(b)
            veze[b].append(a)
        grane = grane_od_veza(veze, kubiti_svi)
        sve_veze = []
        jaki = []
        najvise_koraka = 0
        for grana in grane:
            kandidati = [v for v in grana
                          if v not in grlo and v in readout]
            if not kandidati:
                kandidati = [v for v in grana if v in readout]
            jak = min(kandidati, key=lambda v: readout[v])
            jaki.append(jak)
            roditelj, koraci = roditelji_dijkstra(
                veze, cz_mapa, jak, set(grana))
            if koraci and max(koraci.values()) > najvise_koraka:
                najvise_koraka = max(koraci.values())
            for u in sorted(roditelj.keys()):
                sve_veze.append([roditelj[u], u])
        grlo_cz_log = 0.0
        for a, b in iste:
            sve_veze.append([a, b])
            grlo_cz_log = grlo_cz_log - math.log(
                1.0 - cz_mapa[(a, b)])
        cz_log = 0.0
        cz_zbir = 0.0
        for a, b in sve_veze:
            greska = cz_mapa[(a, b)]
            cz_zbir = cz_zbir + greska
            cz_log = cz_log - math.log(1.0 - greska)
        grlo_readout = 0.0
        for v in grlo:
            grlo_readout = grlo_readout + readout[v]
        vaga_razlika = abs(len(grane[0]) - len(grane[-1]))
        zapis = {"broj": broj,
                 "iste_veze": iste,
                 "velicine_grana": [len(g) for g in grane],
                 "jaki_kubiti": jaki,
                 "cz_log": cz_log,
                 "cz_zbir": cz_zbir,
                 "grlo_cz_log": grlo_cz_log,
                 "grlo_readout_zbir": grlo_readout,
                 "najvise_koraka": najvise_koraka,
                 "vaga_razlika": vaga_razlika}
        zapisi.append(zapis)
        print("SEGMENT MASKA", broj,
              "cz_log", cz_log,
              "cz_zbir", cz_zbir,
              "koraka", najvise_koraka,
              "vaga_razlika", vaga_razlika,
              "grlo_readout", grlo_readout)
    rang = sorted(zapisi,
                  key=lambda z: (z["cz_log"],
                                 z["najvise_koraka"],
                                 z["grlo_readout_zbir"]))
    for mjesto in range(len(rang)):
        z = rang[mjesto]
        print("SEGMENT RANG", mjesto + 1,
              "maska", z["broj"],
              "cz_log", z["cz_log"],
              "koraka", z["najvise_koraka"],
              "vaga_razlika", z["vaga_razlika"],
              "grane", z["velicine_grana"],
              "iste", z["iste_veze"])
    najbolja = rang[0]
    print("SEGMENT NAJFINIJA MASKA", najbolja["broj"])
    for z in zapisi:
        if z["broj"] == 13:
            print("SEGMENT MASKA 13 mjesto u rangu",
                  rang.index(z) + 1,
                  "cz_log", z["cz_log"],
                  "koraka", z["najvise_koraka"])
        if z["broj"] == 14:
            print("SEGMENT MASKA 14 mjesto u rangu",
                  rang.index(z) + 1,
                  "cz_log", z["cz_log"],
                  "koraka", z["najvise_koraka"])
    razlike = []
    for z in zapisi:
        razlike.append(z["cz_log"])
    print("SEGMENT cz_log najmanji", min(razlike),
          "najveci", max(razlike),
          "razlika", max(razlike) - min(razlike))
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "izbacen": IZBACEN,
             "maske": zapisi,
             "rang_brojevi": [z["broj"] for z in rang],
             "najfinija_maska": najbolja["broj"],
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "kubit 146 po mjerenju tog dana",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("maske_fino.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno maske_fino.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()