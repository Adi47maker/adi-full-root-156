# plod_13_14.py qp=1
# FULL ROOT PLOD 13 PREMA PLOD 14 ISTO MJERILO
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

def mjeri_plod(broj, edges, cz_mapa, readout):
    with open("plod_" + str(broj) + "_komande.json",
              encoding="utf-8") as f:
        plod = json.load(f)
    maska_list = plod["maska"]
    iste = plod["iste_veze"]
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
    sve_veze = []
    jaki = []
    najvise_koraka = 0
    grane_zapisi = []
    for grana in grane:
        kandidati = [v for v in grana
                      if v not in grlo and v in readout]
        jak = min(kandidati, key=lambda v: readout[v])
        jaki.append(jak)
        roditelj, koraci = roditelji_dijkstra(
            veze, cz_mapa, jak, set(grana))
        if koraci and max(koraci.values()) > najvise_koraka:
            najvise_koraka = max(koraci.values())
        for u in sorted(roditelj.keys()):
            sve_veze.append([roditelj[u], u])
        proizvod_r = 1.0
        for v in grana:
            proizvod_r = proizvod_r * (1.0 - readout[v])
        nula = 0
        jedan = 0
        for v in grana:
            if maska_list[v] == 0:
                nula = nula + 1
            else:
                jedan = jedan + 1
        grane_zapisi.append({
            "velicina": len(grana), "jak_kubit": jak,
            "vaga_nula": nula, "vaga_jedan": jedan,
            "readout_posto": proizvod_r * 100})
    for a, b in iste:
        sve_veze.append([a, b])
    cz_log = 0.0
    mrtve = 0
    for a, b in sve_veze:
        greska = cz_mapa[(a, b)]
        if greska >= 1.0:
            mrtve = mrtve + 1
        else:
            cz_log = cz_log - math.log(1.0 - greska)
    proizvod_r_f = 1.0
    for v in kubiti_svi:
        proizvod_r_f = proizvod_r_f * (1.0 - readout[v])
    grlo_readout = 0.0
    for v in grlo:
        grlo_readout = grlo_readout + readout[v]
    zapis = {"broj": broj,
             "iste_veze": iste,
             "velicine_grana": [len(g) for g in grane],
             "jaki_kubiti": jaki,
             "grane": grane_zapisi,
             "cz_log_bez146": cz_log,
             "mrtve_veze": mrtve,
             "najvise_koraka": najvise_koraka,
             "readout_posto_bez146": proizvod_r_f * 100,
             "grlo_readout_zbir": grlo_readout,
             "vaga_nula": maska_list.count(0),
             "vaga_jedan": maska_list.count(1)}
    print("SEGMENT PLOD", broj,
          "grane", zapis["velicine_grana"],
          "jaki", jaki,
          "iste", iste)
    print("SEGMENT PLOD", broj,
          "cz_log bez146", cz_log,
          "mrtve", mrtve,
          "koraka", najvise_koraka,
          "readout posto bez146", proizvod_r_f * 100,
          "grlo readout zbir", grlo_readout)
    for g in grane_zapisi:
        print("SEGMENT PLOD", broj,
              "grana velicina", g["velicina"],
              "jak", g["jak_kubit"],
              "vaga nula", g["vaga_nula"],
              "jedan", g["vaga_jedan"],
              "readout posto", g["readout_posto"])
    return zapis

def main():
    print("FULL ROOT PLOD 13 PREMA PLOD 14 ISTO MJERILO")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 13 14 qp=1")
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
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    backend = zapis_graf["backendi"][0]
    edges = []
    for e in backend["edges"]:
        edges.append((e[0], e[1]))
    print("cip veza", len(edges),
          "cz veza", len(cz_mapa) // 2)
    zapis_13 = mjeri_plod(13, edges, cz_mapa, readout)
    zapis_14 = mjeri_plod(14, edges, cz_mapa, readout)
    print("SEGMENT RAZLIKA cz_log 13 minus 14",
          zapis_13["cz_log_bez146"] - zapis_14["cz_log_bez146"])
    print("SEGMENT RAZLIKA grlo readout 13 minus 14",
          zapis_13["grlo_readout_zbir"]
          - zapis_14["grlo_readout_zbir"])
    if zapis_14["cz_log_bez146"] < zapis_13["cz_log_bez146"]:
        print("SEGMENT ZAKLJUCAK po cz_log jaci plod 14")
        jaci = 14
    else:
        print("SEGMENT ZAKLJUCAK po cz_log jaci plod 13")
        jaci = 13
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1,
             "plod_13": zapis_13,
             "plod_14": zapis_14,
             "jaci_po_cz_log": jaci,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "kubit 146 po mjerenju tog dana",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_13_14.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_13_14.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()