# plod_14_stablo.py qp=1
# FULL ROOT PLOD 14 STABLO GRANE NAJGORE VEZE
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
    print("FULL ROOT PLOD 14 STABLO GRANE NAJGORE VEZE")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 STABLO qp=1")
    pocetak_vrijeme = time.time()
    with open("plod_14_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska_list = plod["maska"]
    iste = plod["iste_veze"]
    print("maska 14 duzina", len(maska_list),
          "nula", maska_list.count(0),
          "jedan", maska_list.count(1),
          "bit78", maska_list[78],
          "bit146", maska_list[146])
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
    kubiti_svi = []
    for v in range(N):
        if v != IZBACEN:
            kubiti_svi.append(v)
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
    print("grana", len(grane),
          "velicine", [len(g) for g in grane])
    sve_veze_stabla = []
    grane_zapisi = []
    for redni in range(len(grane)):
        grana = grane[redni]
        kandidati = [v for v in grana
                      if v not in grlo and v in readout]
        jak = min(kandidati, key=lambda v: readout[v])
        roditelj, koraci = roditelji_dijkstra(
            veze, cz_mapa, jak, set(grana))
        veze_grane = []
        for u in sorted(roditelj.keys()):
            veze_grane.append([roditelj[u], u])
        sve_veze_stabla.extend(veze_grane)
        cz_log = 0.0
        veze_sa_greskom = []
        for a, b in veze_grane:
            greska = cz_mapa[(a, b)]
            veze_sa_greskom.append([greska, a, b])
            if greska < 1.0:
                cz_log = cz_log - math.log(1.0 - greska)
        veze_sa_greskom.sort(reverse=True)
        najgore = veze_sa_greskom[:5]
        proizvod_r = 1.0
        for v in grana:
            proizvod_r = proizvod_r * (1.0 - readout[v])
        print("SEGMENT GRANA", redni,
              "velicina", len(grana),
              "jak kubit", jak,
              "readout jakog", readout[jak],
              "koraka najvise", max(koraci.values()),
              "cz_log", cz_log,
              "readout posto", proizvod_r * 100)
        for greska, a, b in najgore:
            print("SEGMENT NAJGORA VEZA grana", redni,
                  a, b, "cz greska", greska)
        grane_zapisi.append({
            "grana": redni, "velicina": len(grana),
            "jak_kubit": jak, "readout_jakog": readout[jak],
            "koraka_najvise": max(koraci.values()),
            "cz_log": cz_log,
            "readout_posto": proizvod_r * 100,
            "veze_stabla": veze_grane,
            "najgore_veze": najgore})
    cz_log_grlo = 0.0
    for a, b in iste:
        greska = cz_mapa[(a, b)]
        print("SEGMENT GRLO VEZA", a, b, "cz greska", greska)
        if greska < 1.0:
            cz_log_grlo = cz_log_grlo - math.log(1.0 - greska)
    cz_log_ukupno = cz_log_grlo
    for g in grane_zapisi:
        cz_log_ukupno = cz_log_ukupno + g["cz_log"]
    print("SEGMENT STABLO veza ukupno",
          len(sve_veze_stabla) + len(iste),
          "cz_log grlo", cz_log_grlo,
          "cz_log ukupno bez146", cz_log_ukupno)
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "iste_veze": iste,
             "grane": grane_zapisi,
             "cz_log_grlo": cz_log_grlo,
             "cz_log_ukupno_bez146": cz_log_ukupno,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "kubit 146 po mjerenju tog dana",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_stablo.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_stablo.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()