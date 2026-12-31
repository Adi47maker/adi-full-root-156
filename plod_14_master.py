# plod_14_master.py qp=1
# FULL ROOT CIP MASTERMAIND MOZAK SVAKA GRESKA ISPRAVLJENA RAZRADJENA NADOGRADJENA
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import heapq
import math
import time
from collections import deque

N = 156
BROJ_IZBACENIH = 4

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
            nova = t - math.log(1.0 - cz_mapa[(v, u)])
            if u not in tezina or nova < tezina[u]:
                tezina[u] = nova
                roditelj[u] = v
                koraci[u] = koraci[v] + 1
                heapq.heappush(gomila, (nova, u))
    return roditelj, koraci

def mjeri(edges, iste, maska_list, cz_mapa, readout, izbaceni):
    iste_skup = set()
    grlo = []
    for a, b in iste:
        iste_skup.add((a, b))
        iste_skup.add((b, a))
        grlo.append(a)
        grlo.append(b)
    kubiti_svi = [v for v in range(N) if v not in izbaceni]
    veze = {}
    for i in kubiti_svi:
        veze[i] = []
    for a, b in edges:
        if a in izbaceni or b in izbaceni:
            continue
        if (a, b) in iste_skup:
            continue
        if cz_mapa[(a, b)] >= 1.0:
            continue
        veze[a].append(b)
        veze[b].append(a)
    grane = grane_od_veza(veze, kubiti_svi)
    otpali = [g[0] for g in grane if len(g) == 1]
    cz_log = 0.0
    for a, b in iste:
        if cz_mapa[(a, b)] >= 1.0:
            return None
        cz_log = cz_log - math.log(1.0 - cz_mapa[(a, b)])
    jaki = []
    najgore = []
    for grana in grane:
        kandidati = [v for v in grana
                      if v not in grlo and v in readout]
        if not kandidati:
            return None
        jak = min(kandidati, key=lambda v: readout[v])
        jaki.append(jak)
        roditelj, koraci = roditelji_dijkstra(
            veze, cz_mapa, jak, set(grana))
        if len(koraci) != len(grana):
            return None
        for u in sorted(roditelj.keys()):
            a = roditelj[u]
            greska = cz_mapa[(a, u)]
            najgore.append([greska, a, u])
            cz_log = cz_log - math.log(1.0 - greska)
    najgore.sort(reverse=True)
    readout_log = 0.0
    for v in kubiti_svi:
        readout_log = readout_log - math.log(1.0 - readout[v])
    nula = 0
    jedan = 0
    for v in kubiti_svi:
        if maska_list[v] == 0:
            nula = nula + 1
        else:
            jedan = jedan + 1
    vaga_razlika = abs(nula - jedan)
    zbir = cz_log + readout_log + 0.05 * vaga_razlika
    if otpali:
        zbir = zbir + 10.0 * len(otpali)
    if len(grane) != 2:
        zbir = zbir + 10.0 * abs(len(grane) - 2)
    return {"izbaceni": sorted(list(izbaceni)),
            "kubita": len(kubiti_svi),
            "vaga_nula": nula, "vaga_jedan": jedan,
            "vaga_razlika": vaga_razlika,
            "grane": [len(g) for g in grane],
            "jaki": jaki, "otpali": otpali,
            "cz_log": cz_log,
            "readout_log": readout_log,
            "readout_posto": math.exp(-readout_log) * 100,
            "najgore_veze": najgore[:5],
            "zbir": zbir}

def ispisi(ime, zapis):
    print("SEGMENT", ime,
          "izbaceni", zapis["izbaceni"],
          "kubita", zapis["kubita"],
          "vaga nula", zapis["vaga_nula"],
          "jedan", zapis["vaga_jedan"],
          "grane", zapis["grane"],
          "jaki", zapis["jaki"],
          "otpali", zapis["otpali"])
    print("SEGMENT", ime,
          "cz_log", zapis["cz_log"],
          "readout_log", zapis["readout_log"],
          "readout posto", zapis["readout_posto"],
          "zbir", zapis["zbir"],
          "najgore", zapis["najgore_veze"])

def main():
    print("FULL ROOT CIP MASTERMAIND MOZAK")
    print("SVAKA GRESKA ISPRAVLJENA RAZRADJENA NADOGRADJENA")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 MASTER qp=1")
    pocetak_vrijeme = time.time()
    with open("plod_14_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska_list = plod["maska"]
    iste = plod["iste_veze"]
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
    mrtve = [[a, b] for a, b in edges if cz_mapa[(a, b)] >= 1.0]
    print("SEGMENT MRTVE VEZE zabranjene u grafu",
          len(mrtve), mrtve)
    grlo = []
    for a, b in iste:
        grlo.append(a)
        grlo.append(b)
    zasticeni = set(grlo + [154, 10])
    print("SEGMENT ZASTICENI grlo i jaki", sorted(zasticeni))
    tezina_kubita = []
    for v in range(N):
        if v in zasticeni:
            continue
        incident = 0.0
        for a, b in edges:
            if a == v or b == v:
                greska = cz_mapa[(a, b)]
                if greska >= 1.0:
                    incident = incident + 1.0
                else:
                    incident = incident - math.log(1.0 - greska)
        tezina = readout[v] + incident
        tezina_kubita.append([tezina, v, maska_list[v],
                              readout[v]])
    tezina_kubita.sort(reverse=True)
    print("SEGMENT NAJTEZI KUBITI prvih 15", tezina_kubita[:15])
    bazen = [stavka[1] for stavka in tezina_kubita[:40]]
    print("SEGMENT BAZEN kandidata", bazen)
    pocetni = set([146, 120, 107, 121])
    najbolji = mjeri(edges, iste, maska_list,
                     cz_mapa, readout, pocetni)
    ispisi("POCETNI", najbolji)
    preskocene_probe = 0
    krug = 0
    while True:
        krug = krug + 1
        poboljsanje = None
        for van in sorted(najbolji["izbaceni"]):
            for unutra in bazen:
                if unutra in najbolji["izbaceni"]:
                    continue
                if maska_list[unutra] != maska_list[van]:
                    continue
                proba_skup = set(najbolji["izbaceni"])
                proba_skup.remove(van)
                proba_skup.add(unutra)
                proba = mjeri(edges, iste, maska_list,
                              cz_mapa, readout, proba_skup)
                if proba is None:
                    preskocene_probe = preskocene_probe + 1
                    continue
                if proba["zbir"] < najbolji["zbir"] - 1e-12:
                    if (poboljsanje is None or
                            proba["zbir"] < poboljsanje["zbir"]):
                        poboljsanje = proba
        if poboljsanje is None:
            print("SEGMENT KRAJ krug", krug,
                  "nema bolje zamjene istog bita",
                  "preskocene probe", preskocene_probe)
            break
        najbolji = poboljsanje
        ispisi("KRUG " + str(krug), najbolji)
        if krug >= 30:
            print("SEGMENT KRAJ krug granica 30",
                  "preskocene probe", preskocene_probe)
            break
    ispisi("MASTER NAJBOLJI", najbolji)
    osnovni = mjeri(edges, iste, maska_list,
                    cz_mapa, readout, set([146]))
    ispisi("OSNOVNI BEZ146", osnovni)
    print("SEGMENT RAZLIKA zbir master minus osnovni",
          najbolji["zbir"] - osnovni["zbir"],
          "cz_log razlika",
          najbolji["cz_log"] - osnovni["cz_log"],
          "readout posto master", najbolji["readout_posto"],
          "osnovni", osnovni["readout_posto"],
          "preskocene probe", preskocene_probe)
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "mrtve_veze": mrtve,
             "zasticeni": sorted(zasticeni),
             "bazen": bazen,
             "preskocene_probe": preskocene_probe,
             "master": najbolji,
             "osnovni_bez146": osnovni,
             "pravilo": "svaka greska ispravlja promatra razradjuje nadogradjuje",
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_master.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_master.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()