# plod_13_bez146.py qp=1
# FULL ROOT PLOD 13 A GRANA BEZ KUBITA 146
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import heapq
import math
import time

N = 156
IZBACEN = 146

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

def prezivljavanje_readout(readout, kubiti):
    proizvod = 1.0
    zbir = 0.0
    for v in kubiti:
        if v in readout:
            proizvod = proizvod * (1.0 - readout[v])
            zbir = zbir + readout[v]
    return proizvod, zbir

def mjeri_cz(ime, veze_stabla, cz_mapa):
    proizvod = 1.0
    zbir = 0.0
    mrtve = 0
    for a, b in veze_stabla:
        greska = cz_mapa[(a, b)]
        zbir = zbir + greska
        if greska >= 1.0:
            mrtve = mrtve + 1
            proizvod = 0.0
        else:
            proizvod = proizvod * (1.0 - greska)
    print("SEGMENT", ime,
          "veza", len(veze_stabla),
          "cz zbir", round(zbir, 6),
          "mrtve veze", mrtve,
          "prezivljavanje cz", round(proizvod, 6),
          "posto", round(proizvod * 100, 3))
    return proizvod, zbir, mrtve

def main():
    print("FULL ROOT PLOD 13 A GRANA BEZ KUBITA 146")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 13 BEZ146 qp=1")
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
    print("cz veza procitano", len(cz_mapa) // 2,
          "readout kubita 146", readout.get(IZBACEN))
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    backend = zapis_graf["backendi"][0]
    edges = []
    for e in backend["edges"]:
        edges.append((e[0], e[1]))
    with open("plod_13_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska_list = plod["maska"]
    iste = plod["iste_veze"]
    print("bit kubita 146 u maski", maska_list[IZBACEN],
          "vaga sa 146 nula", maska_list.count(0),
          "jedan", maska_list.count(1))
    maska_bez = []
    for v in range(N):
        if v != IZBACEN:
            maska_bez.append(maska_list[v])
    print("vaga bez 146 nula", maska_bez.count(0),
          "jedan", maska_bez.count(1),
          "kubita", len(maska_bez))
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
    sve_veze = []
    for kolo in plod["kola"]:
        grana = []
        for sloj in kolo["slojevi"]:
            for v in sloj:
                if v != IZBACEN:
                    grana.append(v)
        jak = kolo["jak_kubit"]
        ime = "A" if kolo["kolo"] == 0 else "B"
        roditelj, koraci = roditelji_dijkstra(
            veze, cz_mapa, jak, set(grana))
        veze_stabla = []
        for u in sorted(roditelj.keys()):
            veze_stabla.append([roditelj[u], u])
            sve_veze.append([roditelj[u], u])
        proizvod_cz, zbir_cz, mrtve = mjeri_cz(
            ime + " BEZ146", veze_stabla, cz_mapa)
        proizvod_r, zbir_r = prezivljavanje_readout(
            readout, grana)
        print("SEGMENT", ime, "BEZ146 kubita", len(grana),
              "dosegnutih", len(koraci),
              "najvise koraka", max(koraci.values()),
              "readout zbir", round(zbir_r, 6),
              "prezivljavanje readout posto",
              round(proizvod_r * 100, 3))
        zapisi.append({"ime": ime, "kubita": len(grana),
                       "cz_prezivljavanje": proizvod_cz,
                       "cz_zbir": zbir_cz, "mrtve": mrtve,
                       "readout_prezivljavanje": proizvod_r,
                       "readout_zbir": zbir_r,
                       "veze_stabla": veze_stabla})
    for a, b in iste:
        sve_veze.append([a, b])
    proizvod_cz_f, zbir_cz_f, mrtve_f = mjeri_cz(
        "F BEZ146", sve_veze, cz_mapa)
    kubiti_f = []
    for v in range(N):
        if v != IZBACEN:
            kubiti_f.append(v)
    proizvod_r_f, zbir_r_f = prezivljavanje_readout(
        readout, kubiti_f)
    print("SEGMENT F BEZ146 kubita", len(kubiti_f),
          "readout zbir", round(zbir_r_f, 6),
          "prezivljavanje readout posto",
          round(proizvod_r_f * 100, 3),
          "zajedno cz i readout posto",
          round(proizvod_cz_f * proizvod_r_f * 100, 3))
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "maska_broj": plod["maska_broj"],
             "izbacen": IZBACEN,
             "bit_izbacenog": maska_list[IZBACEN],
             "grane": zapisi,
             "F": {"kubita": len(kubiti_f),
                   "cz_prezivljavanje": proizvod_cz_f,
                   "readout_prezivljavanje": proizvod_r_f},
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "kubit 146 po mjerenju tog dana",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_13_bez146.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_13_bez146.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()