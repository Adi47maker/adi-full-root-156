# plod_14_readout_par.py qp=1
# FULL ROOT PLOD 14 READOUT PAR BIT0 BIT1 VAGA7474 SUMA MJERENJE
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
from plod_14_greedy_veze import KAZNA
from plod_14_master4 import ZABRANJENE

N = 156
SHOTS = 20000

def ocijeni(dodatni, edges, iste_skup, iste, maska_list,
            cz_mapa, readout):
    izbaceni = set(IZBACENI) | set(dodatni)
    kubiti_svi, veze = napravi_veze(
        edges, iste_skup, izbaceni, cz_mapa)
    veze_kolo = copy.deepcopy(veze)
    for a, b in ZABRANJENE:
        if b in veze_kolo.get(a, []):
            veze_kolo[a].remove(b)
        if a in veze_kolo.get(b, []):
            veze_kolo[b].remove(a)
    edges_kolo = [e for e in edges
                  if tuple(sorted(e)) not in ZABRANJENE]
    grane = grane_od_veza(veze_kolo, kubiti_svi)
    if len(grane) != 2:
        return None
    aktivni = grane[0] + grane[1]
    vaga_nula = sum(1 for v in aktivni if maska_list[v] == 0)
    vaga_jedan = sum(1 for v in aktivni if maska_list[v] == 1)
    if vaga_nula != vaga_jedan:
        return None
    grane_podaci = []
    for redni in range(2):
        if KORIJENI[redni] not in grane[redni]:
            return None
        veze_stabla, skok = tezinsko_stablo_red(
            veze_kolo, KORIJENI[redni],
            set(grane[redni]), cz_mapa, KAZNA)
        grane_podaci.append(
            (KORIJENI[redni], veze_stabla, grane[redni]))
    kolo = gradi_puno(grane_podaci, iste, maska_list, True)
    mjerenje = suma_kola(kolo, aktivni, edges_kolo,
                         cz_mapa, readout)
    return {"dodatni": dodatni,
            "izbaceni": sorted(izbaceni),
            "kubita": len(aktivni),
            "vaga_nula": vaga_nula,
            "vaga_jedan": vaga_jedan,
            "velicine": [len(g) for g in grane],
            "cz": mjerenje["cz"],
            "dubina": mjerenje["dubina"],
            "suma_cz": mjerenje["suma_cz_greske"],
            "suma_readout": mjerenje["suma_readout_greske"],
            "suma_ukupno": mjerenje["suma_ukupno"],
            "prezivljavanje":
                mjerenje["prezivljavanje_ukupno"],
            "najgore_cz_veze": mjerenje["najgore_cz_veze"],
            "kolo": kolo, "grane": grane}

def main():
    print("FULL ROOT PLOD 14 READOUT PAR VAGA7474")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 READOUT PAR qp=1")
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
    osnova = ocijeni([], edges, iste_skup, iste, maska_list,
                     cz_mapa, readout)
    print("SEGMENT OSNOVA MASTER4 kubita", osnova["kubita"],
          "vaga", osnova["vaga_nula"], osnova["vaga_jedan"],
          "cz", osnova["cz"], "dubina", osnova["dubina"],
          "suma ukupno", round(osnova["suma_ukupno"], 6),
          "prezivljavanje",
          round(osnova["prezivljavanje"], 6))
    aktivni = [v for v in range(N) if v not in IZBACENI]
    kandidati = {0: [], 1: []}
    for v in aktivni:
        if v in grlo or v in KORIJENI:
            continue
        kandidati[maska_list[v]].append(v)
    for bit in [0, 1]:
        kandidati[bit] = sorted(
            kandidati[bit],
            key=lambda v: readout.get(v, 0.0),
            reverse=True)[:10]
        print("SEGMENT KANDIDATI BIT", bit,
              [(v, round(readout.get(v, 0.0), 6))
               for v in kandidati[bit]])
    rezultati = []
    for a in kandidati[0]:
        for b in kandidati[1]:
            r = ocijeni([a, b], edges, iste_skup, iste,
                        maska_list, cz_mapa, readout)
            if r is not None:
                rezultati.append(r)
    rezultati = sorted(rezultati,
                       key=lambda x: x["suma_ukupno"])
    print("SEGMENT CIJELIH PAROVA", len(rezultati))
    from qiskit_aer import AerSimulator
    simulator = AerSimulator(method="stabilizer")
    zapisi = []
    for rang in range(min(5, len(rezultati))):
        r = rezultati[rang]
        dozvoljeni = dozvoljeni_kolo(
            "PUNO", maska_list, r["grane"])
        brojanja = simulator.run(
            r["kolo"], shots=SHOTS).result().get_counts()
        dobri = sum(broj for izlaz, broj in brojanja.items()
                    if izlaz in dozvoljeni)
        zapis = {"rang": rang,
                 "dodatni": r["dodatni"],
                 "izbaceni": r["izbaceni"],
                 "kubita": r["kubita"],
                 "vaga_nula": r["vaga_nula"],
                 "vaga_jedan": r["vaga_jedan"],
                 "velicine": r["velicine"],
                 "cz": r["cz"], "dubina": r["dubina"],
                 "suma_cz": r["suma_cz"],
                 "suma_readout": r["suma_readout"],
                 "suma_ukupno": r["suma_ukupno"],
                 "prezivljavanje": r["prezivljavanje"],
                 "najgore_cz_veze": r["najgore_cz_veze"],
                 "lokalni_dobri": dobri, "shots": SHOTS}
        zapisi.append(zapis)
        print("SEGMENT RANG", rang,
              "dodatni", r["dodatni"],
              "izbaceni", r["izbaceni"],
              "kubita", r["kubita"],
              "vaga", r["vaga_nula"], r["vaga_jedan"],
              "velicine", r["velicine"],
              "cz", r["cz"], "dubina", r["dubina"],
              "suma ukupno", round(r["suma_ukupno"], 6),
              "prezivljavanje",
              round(r["prezivljavanje"], 6),
              "lokalni dobri", dobri)
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "master4_izbaceni": IZBACENI,
             "zabranjene": [list(z) for z in ZABRANJENE],
             "korijeni": KORIJENI, "kazna": KAZNA,
             "iste_grlo": iste,
             "cijelih_parova": len(rezultati),
             "top5": zapisi,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_readout_par.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_readout_par.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()