# plod_14_readout_par31.py qp=1
# FULL ROOT PLOD 14 READOUT PAR31 MASTER34 FLESH KINGSTON VAGA4444
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
import copy
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze
from plod_14_puno_barrier import gradi_puno
from plod_14_puno_nivo1 import gradi_grana
from plod_14_lokalni_dokaz2 import dozvoljeni_kolo
from plod_14_bez111112 import suma_kola
from plod_14_tezinsko_stablo import KORIJENI
from plod_14_tezinsko_stablo2 import tezinsko_stablo_red
from plod_14_greedy_veze import KAZNA
from plod_14_master4 import ZABRANJENE
from plod_14_master34 import IZBACENI34
from plod_14_readout_par import ocijeni

N = 156
SHOTS = 20000
OSNOVA_DODATNI = [131, 116, 48, 100, 12, 11, 72, 106, 32, 119, 58, 86, 101, 102, 145, 130, 24, 114, 0, 138, 115, 1, 2, 99, 18, 31, 133, 132, 6, 5, 87, 97, 30, 80, 85, 71, 70, 60, 4, 108, 16, 3, 22, 23, 135, 134, 155, 139, 14, 13, 153, 154, 20, 84, 36, 21, 95, 94, 19, 15]

def detalj_ab_puno(izbaceni, edges, iste_skup, iste,
                   maska_list, cz_mapa, readout, simulator):
    kubiti_svi, veze = napravi_veze(
        edges, iste_skup, set(izbaceni), cz_mapa)
    veze_kolo = copy.deepcopy(veze)
    for a, b in ZABRANJENE:
        if b in veze_kolo.get(a, []):
            veze_kolo[a].remove(b)
        if a in veze_kolo.get(b, []):
            veze_kolo[b].remove(a)
    edges_kolo = [e for e in edges
                  if tuple(sorted(e)) not in ZABRANJENE]
    grane = grane_od_veza(veze_kolo, kubiti_svi)
    aktivni = grane[0] + grane[1]
    grane_podaci = []
    skokovi = []
    for redni in range(2):
        veze_stabla, skok = tezinsko_stablo_red(
            veze_kolo, KORIJENI[redni],
            set(grane[redni]), cz_mapa, KAZNA)
        skokovi.append(max(skok.values()))
        grane_podaci.append(
            (KORIJENI[redni], veze_stabla, grane[redni]))
    kola = [("A", gradi_grana(grane_podaci[0], maska_list),
             grane[0]),
            ("B", gradi_grana(grane_podaci[1], maska_list),
             grane[1]),
            ("PUNO", gradi_puno(grane_podaci, iste,
                                maska_list, True),
             aktivni)]
    zapisi = []
    for ime, kolo, aktivni_kolo in kola:
        mjerenje = suma_kola(kolo, aktivni_kolo, edges_kolo,
                             cz_mapa, readout)
        dozvoljeni = dozvoljeni_kolo(ime, maska_list, grane)
        brojanja = simulator.run(
            kolo, shots=SHOTS).result().get_counts()
        dobri = sum(broj for izlaz, broj in brojanja.items()
                    if izlaz in dozvoljeni)
        zapis = {"kolo": ime, "nivo": 1,
                 "kubita": len(aktivni_kolo),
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
                 "lokalni_dobri": dobri, "shots": SHOTS,
                 "posteno": dobri == SHOTS}
        zapisi.append(zapis)
        print("SEGMENT DETALJ KOLO", ime,
              "kubita", zapis["kubita"],
              "cz", zapis["cz"],
              "dubina", zapis["dubina"],
              "suma cz", round(zapis["suma_cz"], 6),
              "suma readout",
              round(zapis["suma_readout"], 6),
              "suma ukupno", round(zapis["suma_ukupno"], 6),
              "prezivljavanje",
              round(zapis["prezivljavanje"], 6),
              "lokalni dobri", dobri,
              "posteno", zapis["posteno"])
    spirala = {"A_velicina": len(grane[0]),
               "B_velicina": len(grane[1]),
               "razlika_A_B": len(grane[0]) - len(grane[1]),
               "korijeni": KORIJENI,
               "najveci_skok_A": skokovi[0],
               "najveci_skok_B": skokovi[1],
               "iste_grlo": iste,
               "zabranjene": [list(z) for z in ZABRANJENE]}
    print("SEGMENT SPIRALA A", spirala["A_velicina"],
          "B", spirala["B_velicina"],
          "razlika", spirala["razlika_A_B"],
          "korijeni", KORIJENI,
          "najveci skok A", skokovi[0],
          "B", skokovi[1],
          "iste grlo", iste,
          "zabranjene", ZABRANJENE)
    puno = zapisi[2]
    koza = 100.0 * puno["suma_readout"] / puno["suma_ukupno"]
    zivci = 100.0 * puno["suma_cz"] / puno["suma_ukupno"]
    flesh = {"cip": "ibm_kingston",
             "cip_ukupno": 156,
             "cip_zivo_aktivno": len(aktivni),
             "cip_uklonjeno": len(izbaceni),
             "mozak_korijeni": KORIJENI,
             "stablo_veze_A": zapisi[0]["cz"],
             "stablo_veze_B": zapisi[1]["cz"],
             "grana_A": len(grane[0]),
             "grana_B": len(grane[1]),
             "grlo_iste_veze": iste,
             "koza_readout_suma": puno["suma_readout"],
             "koza_postotak_bola": koza,
             "zivci_cz_suma": puno["suma_cz"],
             "zivci_postotak_bola": zivci,
             "disanje_dubina": puno["dubina"],
             "suma_ukupno_sum": puno["suma_ukupno"],
             "prezivljavanje": puno["prezivljavanje"],
             "lokalni_dobri": puno["lokalni_dobri"]}
    print("SEGMENT FLESH CIP kingston ukupno 156 zivo",
          flesh["cip_zivo_aktivno"],
          "uklonjeno", flesh["cip_uklonjeno"],
          "MOZAK korijeni", KORIJENI)
    print("SEGMENT FLESH STABLO veze A",
          flesh["stablo_veze_A"], "B", flesh["stablo_veze_B"],
          "GRANE A", flesh["grana_A"], "B", flesh["grana_B"],
          "GRLO", iste)
    print("SEGMENT FLESH KOZA readout suma",
          round(flesh["koza_readout_suma"], 6),
          "postotak bola", round(koza, 2),
          "ZIVCI cz suma", round(flesh["zivci_cz_suma"], 6),
          "postotak bola", round(zivci, 2))
    print("SEGMENT FLESH DISANJE dubina",
          flesh["disanje_dubina"],
          "ZIVOT prezivljavanje",
          round(flesh["prezivljavanje"], 6),
          "lokalni dobri", flesh["lokalni_dobri"],
          "suma ukupno", round(flesh["suma_ukupno_sum"], 6))
    return zapisi, spirala, flesh

def main():
    print("FULL ROOT PLOD 14 READOUT PAR31 MASTER34 FLESH KINGSTON VAGA4444")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 READOUT PAR31 qp=1")
    pocetak_vrijeme = time.time()
    with open("plod_14_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska_list = plod["maska"]
    iste = plod["iste_veze"]
    with open("kalibracija_ibm_kingston.json",
              encoding="utf-8") as f:
        kalibracija = json.load(f)
    print("SEGMENT KALIBRACIJA cip", kalibracija["cip"],
          "vrijeme", kalibracija["kalibracija_vrijeme"])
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
    print("SEGMENT OSNOVA MASTER34 kubita", osnova["kubita"],
          "vaga", osnova["vaga_nula"], osnova["vaga_jedan"],
          "velicine", osnova["velicine"],
          "cz", osnova["cz"], "dubina", osnova["dubina"],
          "suma cz", round(osnova["suma_cz"], 6),
          "suma readout", round(osnova["suma_readout"], 6),
          "suma ukupno", round(osnova["suma_ukupno"], 6),
          "prezivljavanje",
          round(osnova["prezivljavanje"], 6))
    kubiti_svi, veze = napravi_veze(
        edges, iste_skup, set(IZBACENI34), cz_mapa)
    veze_kolo = copy.deepcopy(veze)
    for a, b in ZABRANJENE:
        if b in veze_kolo.get(a, []):
            veze_kolo[a].remove(b)
        if a in veze_kolo.get(b, []):
            veze_kolo[b].remove(a)
    aktivni = [v for v in range(N) if v not in IZBACENI34]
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
              "suma cz", round(r["suma_cz"], 6),
              "suma readout", round(r["suma_readout"], 6),
              "suma ukupno", round(r["suma_ukupno"], 6),
              "prezivljavanje",
              round(r["prezivljavanje"], 6),
              "lokalni dobri", dobri)
    detalj = []
    spirala = {}
    flesh = {}
    if zapisi:
        detalj, spirala, flesh = detalj_ab_puno(
            zapisi[0]["izbaceni"], edges, iste_skup, iste,
            maska_list, cz_mapa, readout, simulator)
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "master34_izbaceni": IZBACENI34,
             "kalibracija_cip": kalibracija["cip"],
             "kalibracija_vrijeme":
                 kalibracija["kalibracija_vrijeme"],
             "zabranjene": [list(z) for z in ZABRANJENE],
             "korijeni": KORIJENI, "kazna": KAZNA,
             "iste_grlo": iste,
             "sigurni_bit0": sigurni[0],
             "sigurni_bit1": sigurni[1],
             "cijelih_parova": len(rezultati),
             "top5": zapisi,
             "rang0_detalj_ab_puno": detalj,
             "rang0_spirala": spirala,
             "rang0_flesh": flesh,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(
        tekst.encode("utf-8")).hexdigest()
    with open("plod_14_readout_par31.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_readout_par31.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()