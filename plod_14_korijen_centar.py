# plod_14_korijen_centar.py qp=1
# FULL ROOT PLOD 14 KORIJEN CENTAR 128 28 PREMA STAROM 154 10 BFS
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
from collections import deque
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze, stablo_grane
from plod_14_puno_barrier import gradi_puno
from plod_14_puno_nivo1 import gradi_grana
from plod_14_lokalni_dokaz2 import dozvoljeni_kolo
from plod_14_bez111112 import suma_kola
from plod_14_master3 import IZBACENI

N = 156
SHOTS = 20000

def bfs_stablo(veze, korijen, grana_skup, cz_mapa):
    vidjeni = {korijen}
    red = deque([korijen])
    veze_stabla = []
    while red:
        v = red.popleft()
        susjedi = []
        for susjed in veze.get(v, []):
            if susjed in grana_skup and susjed not in vidjeni:
                susjedi.append(susjed)
        susjedi = sorted(
            susjedi,
            key=lambda x: cz_mapa.get((v, x), 1.0))
        for susjed in susjedi:
            if susjed in vidjeni:
                continue
            vidjeni.add(susjed)
            veze_stabla.append((v, susjed))
            red.append(susjed)
    return veze_stabla, vidjeni

def main():
    print("FULL ROOT PLOD 14 KORIJEN CENTAR 128 28")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 KORIJEN CENTAR qp=1")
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
          "iste grlo", iste)
    stari = []
    for redni in range(2):
        jak, veze_stabla = stablo_grane(
            veze, cz_mapa, grane[redni], grlo, readout)
        stari.append((jak, veze_stabla, grane[redni]))
    centar = []
    for redni, korijen in enumerate([128, 28]):
        veze_stabla, vidjeni = bfs_stablo(
            veze, korijen, set(grane[redni]), cz_mapa)
        print("SEGMENT CENTAR GRANA", redni,
              "korijen", korijen,
              "bit", maska_list[korijen],
              "readout", readout.get(korijen),
              "veza stabla", len(veze_stabla),
              "vidjenih", len(vidjeni),
              "velicina grane", len(grane[redni]))
        centar.append((korijen, veze_stabla, grane[redni]))
    from qiskit_aer import AerSimulator
    simulator = AerSimulator(method="stabilizer")
    dozvoljeni = dozvoljeni_kolo("PUNO", maska_list, grane)
    zapisi = []
    for ime, grane_podaci in [("STARI154_10", stari),
                              ("CENTAR128_28", centar)]:
        for redni in range(2):
            kolo_grana = gradi_grana(
                grane_podaci[redni], maska_list)
            mjerenje = suma_kola(
                kolo_grana, grane[redni], edges,
                cz_mapa, readout)
            print("SEGMENT", ime, "GRANA", redni,
                  "korijen", grane_podaci[redni][0],
                  "cz", mjerenje["cz"],
                  "dubina", mjerenje["dubina"],
                  "suma ukupno",
                  round(mjerenje["suma_ukupno"], 6),
                  "prezivljavanje",
                  round(mjerenje["prezivljavanje_ukupno"], 6))
        kolo = gradi_puno(grane_podaci, iste, maska_list, True)
        mjerenje = suma_kola(kolo, aktivni, edges,
                             cz_mapa, readout)
        brojanja = simulator.run(
            kolo, shots=SHOTS).result().get_counts()
        dobri = sum(broj for izlaz, broj in brojanja.items()
                    if izlaz in dozvoljeni)
        zapis = {"ime": ime,
                 "korijeni": [grane_podaci[0][0],
                              grane_podaci[1][0]],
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
        print("SEGMENT PUNO", ime,
              "korijeni", zapis["korijeni"],
              "cz", zapis["cz"],
              "dubina", zapis["dubina"],
              "suma cz", round(zapis["suma_cz"], 6),
              "suma ukupno", round(zapis["suma_ukupno"], 6),
              "prezivljavanje",
              round(zapis["prezivljavanje"], 6),
              "lokalni dobri", dobri)
        for veza in zapis["najgore_cz_veze"]:
            print("SEGMENT NAJGORA CZ", ime,
                  "veza", veza[0], veza[1],
                  "broj", veza[2],
                  "greska", veza[3])
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "master3_izbaceni": IZBACENI,
             "iste_grlo": iste,
             "mjerenja": zapisi,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_korijen_centar.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_korijen_centar.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()