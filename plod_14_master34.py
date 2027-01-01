# plod_14_master34.py qp=1
# FULL ROOT PLOD 14 MASTER34 SVI SEGMENTI FLESH KINGSTON VAGA4545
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
from plod_14_master33 import IZBACENI33

N = 156
SHOTS = 20000
IZBACENI34 = sorted(IZBACENI33 + [19, 15])

def main():
    print("FULL ROOT PLOD 14 MASTER34 SVI SEGMENTI FLESH KINGSTON VAGA4545")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 MASTER34 qp=1")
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
    kubiti_svi, veze = napravi_veze(
        edges, iste_skup, set(IZBACENI34), cz_mapa)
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
    vaga_nula = sum(1 for v in aktivni if maska_list[v] == 0)
    vaga_jedan = sum(1 for v in aktivni if maska_list[v] == 1)
    print("SEGMENT MASTER34 izbaceni", IZBACENI34,
          "zabranjene", ZABRANJENE,
          "korijeni", KORIJENI, "kazna", KAZNA,
          "kubita", len(aktivni),
          "vaga nula", vaga_nula, "jedan", vaga_jedan,
          "grane", [len(g) for g in grane],
          "iste grlo", iste)
    print("SEGMENT VAGA nula", vaga_nula,
          "jedan", vaga_jedan,
          "razlika", vaga_nula - vaga_jedan,
          "ukupno", len(aktivni),
          "izbaceno", len(IZBACENI34))
    najgori_readout = sorted(
        aktivni, key=lambda v: readout.get(v, 0.0),
        reverse=True)[:10]
    print("SEGMENT READOUT najgori aktivni",
          [(v, maska_list[v],
            round(readout.get(v, 0.0), 6))
           for v in najgori_readout])
    sigurni = {0: [], 1: []}
    for v in aktivni:
        if v in grlo or v in KORIJENI:
            continue
        ostali = [x for x in aktivni if x != v]
        grane_ostali = grane_od_veza(veze_kolo, ostali)
        if len(grane_ostali) == 2:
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
    grane_podaci = []
    skokovi = []
    for redni in range(2):
        veze_stabla, skok = tezinsko_stablo_red(
            veze_kolo, KORIJENI[redni],
            set(grane[redni]), cz_mapa, KAZNA)
        skokovi.append(max(skok.values()))
        print("SEGMENT GRANA", redni,
              "velicina", len(grane[redni]),
              "korijen", KORIJENI[redni],
              "veza stabla", len(veze_stabla),
              "najveci skok", max(skok.values()))
        grane_podaci.append(
            (KORIJENI[redni], veze_stabla, grane[redni]))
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
    kola = [("A", gradi_grana(grane_podaci[0], maska_list),
             grane[0], 46),
            ("B", gradi_grana(grane_podaci[1], maska_list),
             grane[1], 42),
            ("PUNO", gradi_puno(grane_podaci, iste,
                                maska_list, True),
             aktivni, 92)]
    from qiskit_aer import AerSimulator
    simulator = AerSimulator(method="stabilizer")
    zapisi = []
    for ime, kolo, aktivni_kolo, ocekivani_cz in kola:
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
                 "ocekivani_cz": ocekivani_cz,
                 "dubina": mjerenje["dubina"],
                 "suma_cz": mjerenje["suma_cz_greske"],
                 "suma_readout":
                     mjerenje["suma_readout_greske"],
                 "suma_ukupno": mjerenje["suma_ukupno"],
                 "prezivljavanje":
                     mjerenje["prezivljavanje_ukupno"],
                 "najgore_cz_veze":
                     mjerenje["najgore_cz_veze"],
                 "lokalni_dobri": dobri, "shots": SHOTS}
        zapis["posteno"] = (
            zapis["cz"] == ocekivani_cz and dobri == SHOTS)
        zapisi.append(zapis)
        print("SEGMENT KOLO", ime,
              "kubita", zapis["kubita"],
              "nivo 1 cz", zapis["cz"],
              "ocekivani cz", ocekivani_cz,
              "dubina", zapis["dubina"],
              "suma cz", round(zapis["suma_cz"], 6),
              "suma readout",
              round(zapis["suma_readout"], 6),
              "suma ukupno", round(zapis["suma_ukupno"], 6),
              "prezivljavanje",
              round(zapis["prezivljavanje"], 6),
              "lokalni dobri", dobri,
              "posteno", zapis["posteno"])
    puno = zapisi[2]
    koza = 100.0 * puno["suma_readout"] / puno["suma_ukupno"]
    zivci = 100.0 * puno["suma_cz"] / puno["suma_ukupno"]
    flesh = {"cip": "ibm_kingston",
             "kalibracija_vrijeme":
                 kalibracija["kalibracija_vrijeme"],
             "cip_ukupno": 156,
             "cip_zivo_aktivno": len(aktivni),
             "cip_uklonjeno": len(IZBACENI34),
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
             "prezivljavanje": puno["prezivljavanje"]}
    print("SEGMENT FLESH CIP kingston ukupno 156 zivo",
          len(aktivni), "uklonjeno", len(IZBACENI34),
          "MOZAK korijeni", KORIJENI)
    print("SEGMENT FLESH STABLO veze A", zapisi[0]["cz"],
          "B", zapisi[1]["cz"],
          "GRANE A", len(grane[0]), "B", len(grane[1]),
          "GRLO", iste)
    print("SEGMENT FLESH KOZA readout suma",
          round(puno["suma_readout"], 6),
          "postotak bola", round(koza, 2),
          "ZIVCI cz suma", round(puno["suma_cz"], 6),
          "postotak bola", round(zivci, 2))
    print("SEGMENT FLESH DISANJE dubina", puno["dubina"],
          "ZIVOT prezivljavanje",
          round(puno["prezivljavanje"], 6),
          "lokalni dobri", puno["lokalni_dobri"])
    sve_posteno = all(z["posteno"] for z in zapisi)
    print("SEGMENT MASTER34 sve posteno", sve_posteno,
          "vaga", vaga_nula, vaga_jedan)
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "master34_izbaceni": IZBACENI34,
             "zabranjene": [list(z) for z in ZABRANJENE],
             "korijeni": KORIJENI, "kazna": KAZNA,
             "kubita": len(aktivni),
             "vaga_nula": vaga_nula,
             "vaga_jedan": vaga_jedan,
             "grane": [len(g) for g in grane],
             "spirala": spirala, "flesh": flesh,
             "najgori_readout_aktivni": najgori_readout,
             "sigurni_bit0": sigurni[0],
             "sigurni_bit1": sigurni[1],
             "iste_grlo": iste, "kola": zapisi,
             "sve_posteno": sve_posteno,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(
        tekst.encode("utf-8")).hexdigest()
    with open("plod_14_master34.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_master34.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez IBM posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()