# plod_14_tezinsko_stablo2.py qp=1
# FULL ROOT PLOD 14 TEZINSKO STABLO2 ISPRAVKA RED OD KORIJENA
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
import heapq
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze
from plod_14_puno_barrier import gradi_puno
from plod_14_lokalni_dokaz2 import dozvoljeni_kolo
from plod_14_bez111112 import suma_kola
from plod_14_master3 import IZBACENI
from plod_14_tezinsko_stablo import KORIJENI, KAZNE

N = 156
SHOTS = 20000

def tezinsko_stablo_red(veze, korijen, grana_skup,
                        cz_mapa, kazna):
    dist = {korijen: 0.0}
    roditelj = {}
    red = [(0.0, korijen)]
    gotovi = set()
    while red:
        d, v = heapq.heappop(red)
        if v in gotovi:
            continue
        gotovi.add(v)
        for susjed in veze.get(v, []):
            if susjed not in grana_skup:
                continue
            cijena = 1.0 + kazna * cz_mapa.get((v, susjed), 0.0)
            nova = d + cijena
            if susjed not in dist or nova < dist[susjed]:
                dist[susjed] = nova
                roditelj[susjed] = v
                heapq.heappush(red, (nova, susjed))
    skok = {korijen: 0}
    for v in grana_skup:
        if v == korijen:
            continue
        broj = 0
        x = v
        while x != korijen:
            x = roditelj[x]
            broj = broj + 1
        skok[v] = broj
    veze_stabla = []
    for v in grana_skup:
        if v == korijen:
            continue
        veze_stabla.append((roditelj[v], v))
    veze_stabla = sorted(veze_stabla,
                         key=lambda e: skok[e[1]])
    return veze_stabla, skok

def main():
    print("FULL ROOT PLOD 14 TEZINSKO STABLO2 RED OD KORIJENA")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 TEZINSKO STABLO2 qp=1")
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
    iste_skup = set()
    grlo = []
    for a, b in iste:
        iste_skup.add((a, b))
        iste_skup.add((b, a))
        grlo.append(a)
        grlo.append(b)
    izbaceni = set(IZBACENI)
    kubiti_svi, veze = napravi_veze(
        edges, iste_skup, izbaceni, cz_mapa)
    grane = grane_od_veza(veze, kubiti_svi)
    aktivni = grane[0] + grane[1]
    print("SEGMENT MASTER3 izbaceni", IZBACENI,
          "grane", [len(g) for g in grane],
          "korijeni", KORIJENI,
          "iste grlo", iste)
    print("SEGMENT SUSJEDI 84", veze.get(84),
          "85", veze.get(85),
          "bit 84", maska_list[84],
          "bit 85", maska_list[85],
          "readout 84", readout.get(84),
          "readout 85", readout.get(85),
          "cz 84 85", cz_mapa.get((84, 85)))
    from qiskit_aer import AerSimulator
    simulator = AerSimulator(method="stabilizer")
    dozvoljeni = dozvoljeni_kolo("PUNO", maska_list, grane)
    zapisi = []
    for kazna in KAZNE:
        grane_podaci = []
        najveci_skok = []
        for redni in range(2):
            veze_stabla, skok = tezinsko_stablo_red(
                veze, KORIJENI[redni], set(grane[redni]),
                cz_mapa, kazna)
            najveci_skok.append(max(skok.values()))
            grane_podaci.append(
                (KORIJENI[redni], veze_stabla, grane[redni]))
        kolo = gradi_puno(grane_podaci, iste, maska_list, True)
        mjerenje = suma_kola(kolo, aktivni, edges,
                             cz_mapa, readout)
        brojanja = simulator.run(
            kolo, shots=SHOTS).result().get_counts()
        dobri = sum(broj for izlaz, broj in brojanja.items()
                    if izlaz in dozvoljeni)
        zapis = {"kazna": kazna,
                 "korijeni": KORIJENI,
                 "najveci_skok": najveci_skok,
                 "cz": mjerenje["cz"],
                 "dubina": mjerenje["dubina"],
                 "suma_cz": mjerenje["suma_cz_greske"],
                 "suma_readout":
                     mjerenje["suma_readout_greske"],
                 "suma_ukupno": mjerenje["suma_ukupno"],
                 "prezivljavanje":
                     mjerenje["prezivljavanje_ukupno"],
                 "najgore_cz_veze":
                     mjerenje["najgore_cz_veze"],
                 "lokalni_dobri": dobri,
                 "shots": SHOTS}
        zapisi.append(zapis)
        print("SEGMENT KAZNA", kazna,
              "korijeni", KORIJENI,
              "najveci skok", najveci_skok,
              "cz", zapis["cz"],
              "dubina", zapis["dubina"],
              "suma cz", round(zapis["suma_cz"], 6),
              "suma ukupno", round(zapis["suma_ukupno"], 6),
              "prezivljavanje",
              round(zapis["prezivljavanje"], 6),
              "lokalni dobri", dobri)
        for veza in zapis["najgore_cz_veze"][:3]:
            print("SEGMENT NAJGORA CZ kazna", kazna,
                  "veza", veza[0], veza[1],
                  "broj", veza[2],
                  "greska", veza[3])
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "master3_izbaceni": IZBACENI,
             "iste_grlo": iste,
             "korijeni": KORIJENI,
             "susjedi_84": veze.get(84),
             "susjedi_85": veze.get(85),
             "mjerenja": zapisi,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_tezinsko_stablo2.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_tezinsko_stablo2.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()