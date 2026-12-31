# plod_14_bez120.py qp=1
# FULL ROOT PLOD 14 BEZ 120 ISPRAVLJENO MJERILO OTPADANJE NIJE OBILAZAK
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import heapq
import math
import time
from collections import deque

N = 156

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

def mjeri(ime, edges, iste, maska_list, cz_mapa, readout,
          izbaceni, zabranjene_list):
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
    kubiti_svi = [v for v in range(N) if v not in izbaceni]
    veze = {}
    for i in kubiti_svi:
        veze[i] = []
    for a, b in edges:
        if a in izbaceni or b in izbaceni:
            continue
        if (a, b) in iste_skup:
            continue
        if (a, b) in zabranjene:
            continue
        veze[a].append(b)
        veze[b].append(a)
    grane = grane_od_veza(veze, kubiti_svi)
    otpali = []
    for g in grane:
        if len(g) == 1:
            otpali.append(g[0])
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
    proizvod_r = 1.0
    for v in kubiti_svi:
        proizvod_r = proizvod_r * (1.0 - readout[v])
    nula = 0
    jedan = 0
    for v in kubiti_svi:
        if maska_list[v] == 0:
            nula = nula + 1
        else:
            jedan = jedan + 1
    zapis = {"ime": ime,
             "izbaceni": sorted(list(izbaceni)),
             "zabranjene": zabranjene_list,
             "kubita": len(kubiti_svi),
             "vaga_nula": nula, "vaga_jedan": jedan,
             "grane": [g["velicina"] for g in zapisi_grana],
             "jaki": [g["jak_kubit"] for g in zapisi_grana],
             "otpali_kubiti": otpali,
             "posteno": len(otpali) == 0,
             "cz_log_ukupno": cz_log_ukupno,
             "cz_log_po_kubitu": cz_log_ukupno / len(kubiti_svi),
             "readout_posto": proizvod_r * 100,
             "grane_zapisi": zapisi_grana}
    print("SEGMENT SLUCAJ", ime,
          "kubita", zapis["kubita"],
          "vaga nula", nula, "jedan", jedan,
          "grane", zapis["grane"],
          "jaki", zapis["jaki"],
          "otpali", otpali,
          "posteno", zapis["posteno"])
    print("SEGMENT SLUCAJ", ime,
          "cz_log ukupno", cz_log_ukupno,
          "cz_log po kubitu", zapis["cz_log_po_kubitu"],
          "readout posto", zapis["readout_posto"])
    for g in zapisi_grana:
        print("SEGMENT SLUCAJ", ime,
              "grana", g["grana"],
              "cz_log", g["cz_log"],
              "najgore", g["najgore_veze"])
    if otpali:
        print("SEGMENT ISPRAVKA", ime,
              "OTPADANJE nije obilazak, otpali kubiti", otpali)
    return zapis

def main():
    print("FULL ROOT PLOD 14 BEZ 120 ISPRAVLJENO MJERILO")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 BEZ120 qp=1")
    pocetak_vrijeme = time.time()
    with open("plod_14_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska_list = plod["maska"]
    iste = plod["iste_veze"]
    print("maska 14 nula", maska_list.count(0),
          "jedan", maska_list.count(1),
          "bit120", maska_list[120],
          "bit146", maska_list[146],
          "iste", iste)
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
    susjedi_120 = []
    for a, b in edges:
        if a == 120:
            susjedi_120.append(b)
        if b == 120:
            susjedi_120.append(a)
    print("SEGMENT KUBIT 120 bit", maska_list[120],
          "readout", readout.get(120),
          "susjedi", susjedi_120,
          "cz prema susjedima",
          [cz_mapa[(120, s)] for s in susjedi_120])
    slucajevi = [
        ("osnovni bez146", set([146]), []),
        ("sa120 obilazak 111-112", set([146]), [[111, 112]]),
        ("bez120 bez146 obilazak 111-112",
         set([146, 120]), [[111, 112]]),
        ("bez120 bez146 bez obilaska", set([146, 120]), []),
        ("zabranjena 121-120 provjera otpadanja",
         set([146]), [[121, 120]])]
    zapisi = []
    for ime, izbaceni, zabranjene_list in slucajevi:
        zapisi.append(mjeri(ime, edges, iste, maska_list,
                            cz_mapa, readout,
                            izbaceni, zabranjene_list))
    posteni = [z for z in zapisi if z["posteno"]]
    najbolji = min(posteni, key=lambda z: z["cz_log_po_kubitu"])
    print("SEGMENT ZAKLJUCAK najbolji posteni slucaj",
          najbolji["ime"],
          "kubita", najbolji["kubita"],
          "cz_log", najbolji["cz_log_ukupno"],
          "cz_log po kubitu", najbolji["cz_log_po_kubitu"],
          "readout posto", najbolji["readout_posto"],
          "vaga nula", najbolji["vaga_nula"],
          "jedan", najbolji["vaga_jedan"])
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "kubit_120": {"bit": maska_list[120],
                           "readout": readout.get(120),
                           "susjedi": susjedi_120},
             "slucajevi": zapisi,
             "najbolji_posteni_slucaj": najbolji["ime"],
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "kubit 146 po mjerenju tog dana",
                          "kubit 120 po mjerenju tog dana",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_bez120.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_bez120.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()