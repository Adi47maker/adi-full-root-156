# plod_14_greedy_veze.py qp=1
# FULL ROOT PLOD 14 GREEDY VEZE ZABRANA NAJGORIH DUBINA DO 85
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
MAX_DUBINA = 85
RUNDE = 5

def ocijeni(zabranjene, veze, kubiti_svi, edges,
            iste, maska_list, cz_mapa, readout):
    veze_kolo = copy.deepcopy(veze)
    for a, b in zabranjene:
        if b in veze_kolo.get(a, []):
            veze_kolo[a].remove(b)
        if a in veze_kolo.get(b, []):
            veze_kolo[b].remove(a)
    edges_kolo = [e for e in edges
                  if tuple(sorted(e)) not in zabranjene]
    grane = grane_od_veza(veze_kolo, kubiti_svi)
    if len(grane) != 2:
        return None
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
    return {"zabranjene": [list(z) for z in zabranjene],
            "velicine": [len(g) for g in grane],
            "najveci_skok": najveci_skok,
            "cz": mjerenje["cz"],
            "dubina": mjerenje["dubina"],
            "suma_cz": mjerenje["suma_cz_greske"],
            "suma_ukupno": mjerenje["suma_ukupno"],
            "prezivljavanje":
                mjerenje["prezivljavanje_ukupno"],
            "najgore_cz_veze": mjerenje["najgore_cz_veze"],
            "kolo": kolo, "grane": grane}

def main():
    print("FULL ROOT PLOD 14 GREEDY VEZE DUBINA DO 85")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 GREEDY VEZE qp=1")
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
          "max dubina", MAX_DUBINA)
    zabranjene = [(84, 85), (85, 86)]
    najbolji = ocijeni(zabranjene, veze, kubiti_svi, edges,
                       iste, maska_list, cz_mapa, readout)
    print("SEGMENT POCETAK zabranjene", zabranjene,
          "dubina", najbolji["dubina"],
          "suma ukupno", round(najbolji["suma_ukupno"], 6),
          "prezivljavanje",
          round(najbolji["prezivljavanje"], 6))
    historija = []
    for runda in range(RUNDE):
        kandidati = []
        for veza in najbolji["najgore_cz_veze"]:
            kljuc = tuple(sorted([veza[0], veza[1]]))
            if kljuc in zabranjene:
                continue
            if [kljuc[0], kljuc[1]] in iste:
                continue
            kandidati.append(kljuc)
        print("SEGMENT RUNDA", runda,
              "kandidati zabrane", kandidati)
        izbor = None
        for kljuc in kandidati:
            proba = ocijeni(zabranjene + [kljuc], veze,
                            kubiti_svi, edges, iste,
                            maska_list, cz_mapa, readout)
            if proba is None:
                print("SEGMENT PROBA", kljuc,
                      "grane nisu 2, odbaceno")
                continue
            print("SEGMENT PROBA zabrani", kljuc,
                  "dubina", proba["dubina"],
                  "suma ukupno",
                  round(proba["suma_ukupno"], 6),
                  "prezivljavanje",
                  round(proba["prezivljavanje"], 6))
            if proba["dubina"] > MAX_DUBINA:
                continue
            if proba["prezivljavanje"] <= \
                    najbolji["prezivljavanje"]:
                continue
            if izbor is None or proba["prezivljavanje"] > \
                    izbor[1]["prezivljavanje"]:
                izbor = (kljuc, proba)
        if izbor is None:
            print("SEGMENT RUNDA", runda,
                  "nema bolje zabrane, stop")
            break
        zabranjene = zabranjene + [izbor[0]]
        najbolji = izbor[1]
        historija.append({"runda": runda,
                          "zabranjena": list(izbor[0]),
                          "dubina": najbolji["dubina"],
                          "suma_ukupno":
                              najbolji["suma_ukupno"],
                          "prezivljavanje":
                              najbolji["prezivljavanje"]})
        print("SEGMENT IZBOR runda", runda,
              "zabranjena", izbor[0],
              "sve zabranjene", zabranjene,
              "dubina", najbolji["dubina"],
              "suma ukupno",
              round(najbolji["suma_ukupno"], 6),
              "prezivljavanje",
              round(najbolji["prezivljavanje"], 6))
    from qiskit_aer import AerSimulator
    simulator = AerSimulator(method="stabilizer")
    dozvoljeni = dozvoljeni_kolo(
        "PUNO", maska_list, najbolji["grane"])
    brojanja = simulator.run(
        najbolji["kolo"], shots=SHOTS).result().get_counts()
    dobri = sum(broj for izlaz, broj in brojanja.items()
                if izlaz in dozvoljeni)
    print("SEGMENT KONACNO zabranjene", zabranjene,
          "cz", najbolji["cz"],
          "dubina", najbolji["dubina"],
          "suma ukupno", round(najbolji["suma_ukupno"], 6),
          "prezivljavanje",
          round(najbolji["prezivljavanje"], 6),
          "lokalni dobri", dobri)
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "master3_izbaceni": IZBACENI,
             "iste_grlo": iste,
             "korijeni": KORIJENI, "kazna": KAZNA,
             "max_dubina": MAX_DUBINA,
             "zabranjene_konacno":
                 [list(z) for z in zabranjene],
             "historija": historija,
             "cz": najbolji["cz"],
             "dubina": najbolji["dubina"],
             "suma_cz": najbolji["suma_cz"],
             "suma_ukupno": najbolji["suma_ukupno"],
             "prezivljavanje": najbolji["prezivljavanje"],
             "najgore_cz_veze": najbolji["najgore_cz_veze"],
             "lokalni_dobri": dobri, "shots": SHOTS,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_greedy_veze.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_greedy_veze.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()