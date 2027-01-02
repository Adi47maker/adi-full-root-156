# plod_14_bez8586.py qp=1
# FULL ROOT PLOD 14 BEZ8586 KAZNA10 PUT 77 85 MJERENJE
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
import copy
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze
from plod_14_puno_barrier import gradi_puno
from plod_14_lokalni_dokaz2 import dozvoljeni_kolo
from plod_14_bez111112 import suma_kola
from plod_14_master3 import IZBACENI
from plod_14_tezinsko_stablo import KORIJENI
from plod_14_tezinsko_stablo2 import tezinsko_stablo_red

N = 156
SHOTS = 20000
KAZNA = 10

def main():
    print("FULL ROOT PLOD 14 BEZ8586 KAZNA10 PUT 77 85")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 BEZ8586 qp=1")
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
    print("SEGMENT MASTER3 izbaceni", IZBACENI,
          "korijeni", KORIJENI, "kazna", KAZNA,
          "iste grlo", iste)
    print("SEGMENT SUSJEDI 85", veze.get(85),
          "86", veze.get(86),
          "cz 77 85", cz_mapa.get((77, 85)),
          "cz 85 86", cz_mapa.get((85, 86)),
          "cz 86 87", cz_mapa.get((86, 87)))
    from qiskit_aer import AerSimulator
    simulator = AerSimulator(method="stabilizer")
    slucajevi = [("BEZ8485", [(84, 85)]),
                 ("BEZ8485_8586", [(84, 85), (85, 86)])]
    zapisi = []
    for ime, zabranjene in slucajevi:
        veze_kolo = copy.deepcopy(veze)
        for a, b in zabranjene:
            if b in veze_kolo.get(a, []):
                veze_kolo[a].remove(b)
            if a in veze_kolo.get(b, []):
                veze_kolo[b].remove(a)
        edges_kolo = []
        for e in edges:
            if tuple(sorted(e)) in zabranjene:
                continue
            edges_kolo.append(e)
        grane = grane_od_veza(veze_kolo, kubiti_svi)
        velicine = [len(g) for g in grane]
        print("SEGMENT", ime,
              "zabranjene", zabranjene,
              "grana broj", len(grane),
              "velicine", velicine,
              "susjedi 85", veze_kolo.get(85),
              "susjedi 86", veze_kolo.get(86))
        if len(grane) != 2:
            zapisi.append({"ime": ime, "cijelo": False,
                           "velicine": velicine})
            continue
        aktivni = grane[0] + grane[1]
        grane_podaci = []
        najveci_skok = []
        for redni in range(2):
            veze_stabla, skok = tezinsko_stablo_red(
                veze_kolo, KORIJENI[redni],
                set(grane[redni]), cz_mapa, KAZNA)
            najveci_skok.append(max(skok.values()))
            grane_podaci.append(
                (KORIJENI[redni], veze_stabla, grane[redni]))
        kolo = gradi_puno(grane_podaci, iste, maska_list, True)
        mjerenje = suma_kola(kolo, aktivni, edges_kolo,
                             cz_mapa, readout)
        dozvoljeni = dozvoljeni_kolo("PUNO", maska_list, grane)
        brojanja = simulator.run(
            kolo, shots=SHOTS).result().get_counts()
        dobri = sum(broj for izlaz, broj in brojanja.items()
                    if izlaz in dozvoljeni)
        zapis = {"ime": ime, "kazna": KAZNA,
                 "korijeni": KORIJENI,
                 "zabranjene": [list(z) for z in zabranjene],
                 "velicine": velicine,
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
                 "shots": SHOTS, "cijelo": True}
        zapisi.append(zapis)
        print("SEGMENT PUNO", ime,
              "najveci skok", najveci_skok,
              "cz", zapis["cz"],
              "dubina", zapis["dubina"],
              "suma cz", round(zapis["suma_cz"], 6),
              "suma ukupno", round(zapis["suma_ukupno"], 6),
              "prezivljavanje",
              round(zapis["prezivljavanje"], 6),
              "lokalni dobri", dobri)
        for veza in zapis["najgore_cz_veze"][:3]:
            print("SEGMENT NAJGORA CZ", ime,
                  "veza", veza[0], veza[1],
                  "broj", veza[2],
                  "greska", veza[3])
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "master3_izbaceni": IZBACENI,
             "iste_grlo": iste,
             "korijeni": KORIJENI, "kazna": KAZNA,
             "mjerenja": zapisi,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_bez8586.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_bez8586.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()