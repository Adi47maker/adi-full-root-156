# heron2_master32_flesh.py qp=1
# HERON2 KINGSTON FEZ MASTER32 PAR29 FLESH BFS ISTI REZ
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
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
from plod_14_master32 import IZBACENI32

SHOTS = 20000
SKUPOVI = {
    "MASTER32": IZBACENI32,
    "PAR29": sorted(IZBACENI32 + [95, 94]),
}
CIPOVI = ["ibm_kingston", "ibm_fez"]

def ucitaj_kalibraciju(cip):
    with open("kalibracija_" + cip + ".json",
              encoding="utf-8") as f:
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
    return kalibracija, cz_mapa, readout

def izmjeri(cip, ime_skupa, izbaceni, edges, iste_skup,
            iste, maska_list, simulator):
    kalibracija, cz_mapa, readout = ucitaj_kalibraciju(cip)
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
    vaga_nula = sum(1 for v in aktivni if maska_list[v] == 0)
    vaga_jedan = sum(1 for v in aktivni if maska_list[v] == 1)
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
        zapis = {"kolo": ime, "kubita": len(aktivni_kolo),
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
                 "posteno": dobri == SHOTS}
        zapisi.append(zapis)
        print("SEGMENT", cip, ime_skupa, "KOLO", ime,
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
    puno = zapisi[2]
    koza = 100.0 * puno["suma_readout"] / puno["suma_ukupno"]
    zivci = 100.0 * puno["suma_cz"] / puno["suma_ukupno"]
    print("SEGMENT FLESH", cip, ime_skupa,
          "CIP zivo", len(aktivni),
          "uklonjeno", len(izbaceni),
          "vaga", vaga_nula, vaga_jedan,
          "MOZAK korijeni", KORIJENI,
          "GRANE A", len(grane[0]), "B", len(grane[1]),
          "skok A", skokovi[0], "B", skokovi[1],
          "GRLO", iste)
    print("SEGMENT FLESH BOL", cip, ime_skupa,
          "KOZA postotak", round(koza, 2),
          "ZIVCI postotak", round(zivci, 2),
          "DISANJE dubina", puno["dubina"],
          "ZIVOT prezivljavanje",
          round(puno["prezivljavanje"], 6))
    return {"cip": cip, "skup": ime_skupa,
            "kalibracija_vrijeme":
                kalibracija["kalibracija_vrijeme"],
            "izbaceni": izbaceni,
            "kubita": len(aktivni),
            "vaga": [vaga_nula, vaga_jedan],
            "grane": [len(grane[0]), len(grane[1])],
            "skokovi": skokovi,
            "koza_postotak_bola": koza,
            "zivci_postotak_bola": zivci,
            "kola": zapisi}

def main():
    print("HERON2 KINGSTON FEZ MASTER32 PAR29 FLESH BFS")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("HERON2 MASTER32 FLESH qp=1")
    with open("plod_14_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska_list = plod["maska"]
    iste = plod["iste_veze"]
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    backend = zapis_graf["backendi"][0]
    edges = [(e[0], e[1]) for e in backend["edges"]]
    iste_skup = set()
    for a, b in iste:
        iste_skup.add((a, b))
        iste_skup.add((b, a))
    from qiskit_aer import AerSimulator
    simulator = AerSimulator(method="stabilizer")
    rezultati = []
    for ime_skupa, izbaceni in SKUPOVI.items():
        for cip in CIPOVI:
            rezultati.append(izmjeri(
                cip, ime_skupa, izbaceni, edges, iste_skup,
                iste, maska_list, simulator))
    for ime_skupa in SKUPOVI:
        kingston = [r for r in rezultati
                    if r["skup"] == ime_skupa
                    and r["cip"] == "ibm_kingston"][0]
        fez = [r for r in rezultati
               if r["skup"] == ime_skupa
               and r["cip"] == "ibm_fez"][0]
        k_puno = kingston["kola"][2]
        f_puno = fez["kola"][2]
        print("SEGMENT USPOREDBA", ime_skupa,
              "suma kingston",
              round(k_puno["suma_ukupno"], 6),
              "fez", round(f_puno["suma_ukupno"], 6),
              "razlika kingston minus fez",
              round(k_puno["suma_ukupno"]
                    - f_puno["suma_ukupno"], 6),
              "prezivljavanje kingston",
              round(k_puno["prezivljavanje"], 6),
              "fez", round(f_puno["prezivljavanje"], 6))
    zapis = {"qp": 1, "heron2": rezultati,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(
        tekst.encode("utf-8")).hexdigest()
    with open("heron2_master32_flesh.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno heron2_master32_flesh.json sha256",
          zapis["sha256"])
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()