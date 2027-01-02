# plod_14_readout_par26.py qp=1
# FULL ROOT PLOD 14 READOUT PAR26 MASTER29 SIGURNI PAROVI VAGA4949
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
import copy
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze
from plod_14_lokalni_dokaz2 import dozvoljeni_kolo
from plod_14_tezinsko_stablo import KORIJENI
from plod_14_greedy_veze import KAZNA
from plod_14_master4 import ZABRANJENE
from plod_14_master29 import IZBACENI29
from plod_14_readout_par import ocijeni

N = 156
SHOTS = 20000
OSNOVA_DODATNI = [131, 116, 48, 100, 12, 11, 72, 106, 32, 119, 58, 86, 101, 102, 145, 130, 24, 114, 0, 138, 115, 1, 2, 99, 18, 31, 133, 132, 6, 5, 87, 97, 30, 80, 85, 71, 70, 60, 4, 108, 16, 3, 22, 23, 135, 134, 155, 139, 14, 13]

def main():
    print("FULL ROOT PLOD 14 READOUT PAR26 VAGA4949")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 READOUT PAR26 qp=1")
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
    edges = [(e[0], e[1]) for e in backend["edges"]]
    iste_skup = set()
    grlo = []
    for a, b in iste:
        iste_skup.add((a, b))
        iste_skup.add((b, a))
        grlo.append(a)
        grlo.append(b)
    osnova = ocijeni(OSNOVA_DODATNI, edges, iste_skup, iste,
                     maska_list, cz_mapa, readout)
    print("SEGMENT OSNOVA MASTER29 kubita", osnova["kubita"],
          "vaga", osnova["vaga_nula"], osnova["vaga_jedan"],
          "cz", osnova["cz"], "dubina", osnova["dubina"],
          "suma ukupno", round(osnova["suma_ukupno"], 6),
          "prezivljavanje",
          round(osnova["prezivljavanje"], 6))
    kubiti_svi, veze = napravi_veze(
        edges, iste_skup, set(IZBACENI29), cz_mapa)
    veze_kolo = copy.deepcopy(veze)
    for a, b in ZABRANJENE:
        if b in veze_kolo.get(a, []):
            veze_kolo[a].remove(b)
        if a in veze_kolo.get(b, []):
            veze_kolo[b].remove(a)
    aktivni = [v for v in range(N) if v not in IZBACENI29]
    sigurni = {0: [], 1: []}
    for v in aktivni:
        if v in grlo or v in KORIJENI:
            continue
        ostali = [x for x in aktivni if x != v]
        grane = grane_od_veza(veze_kolo, ostali)
        if len(grane) == 2:
            sigurni[maska_list[v]].append(v)
    for bit in [0, 1]:
        sigurni[bit] = sorted(
            sigurni[bit],
            key=lambda v: readout.get(v, 0.0),
            reverse=True)
        print("SEGMENT SIGURNI BIT", bit,
              "broj", len(sigurni[bit]),
              [(v, round(readout.get(v, 0.0), 6))
               for v in sigurni[bit][:10]])
    rezultati = []
    for a in sigurni[0]:
        for b in sigurni[1]:
            r = ocijeni(OSNOVA_DODATNI + [a, b], edges,
                        iste_skup, iste, maska_list,
                        cz_mapa, readout)
            if r is not None:
                r["novi_par"] = [a, b]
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
                 "novi_par": r["novi_par"],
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
              "novi par", r["novi_par"],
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
             "master29_izbaceni": IZBACENI29,
             "zabranjene": [list(z) for z in ZABRANJENE],
             "korijeni": KORIJENI, "kazna": KAZNA,
             "iste_grlo": iste,
             "sigurni_bit0": sigurni[0],
             "sigurni_bit1": sigurni[1],
             "cijelih_parova": len(rezultati),
             "top5": zapisi,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(
        tekst.encode("utf-8")).hexdigest()
    with open("plod_14_readout_par26.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_readout_par26.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()