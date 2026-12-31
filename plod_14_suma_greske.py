# plod_14_suma_greske.py qp=1
# FULL ROOT PLOD 14 SUMA GRESKE A B PUNO CZ READOUT KALIBRACIJA
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
import math
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze, stablo_grane
from plod_14_puno_barrier import gradi_puno
from plod_14_puno_nivo1 import gradi_grana
from plod_14_cz_veze import cz_po_vezi

N = 156

def main():
    print("FULL ROOT PLOD 14 SUMA GRESKE A B PUNO")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 SUMA GRESKE qp=1")
    pocetak_vrijeme = time.time()
    with open("plod_14_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska_list = plod["maska"]
    iste = plod["iste_veze"]
    with open("plod_14_master2.json", encoding="utf-8") as f:
        master2 = json.load(f)
    master = master2["master2"]
    izbaceni = set(master["izbaceni"])
    print("SEGMENT MASTER izbaceni", master["izbaceni"],
          "kubita", master["kubita"],
          "vaga nula", master["vaga_nula"],
          "jedan", master["vaga_jedan"],
          "grane", master["grane"],
          "jaki", master["jaki"],
          "iste grlo", iste)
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
    kubiti_svi, veze = napravi_veze(
        edges, iste_skup, izbaceni, cz_mapa)
    grane = grane_od_veza(veze, kubiti_svi)
    grane_podaci = []
    for redni in range(len(grane)):
        grana = grane[redni]
        jak, veze_stabla = stablo_grane(
            veze, cz_mapa, grana, grlo, readout)
        print("SEGMENT GRANA", redni,
              "velicina", len(grana),
              "jak kubit", jak,
              "veza stabla", len(veze_stabla))
        grane_podaci.append((jak, veze_stabla, grana))
    kola = []
    kola.append(("A", gradi_grana(grane_podaci[0], maska_list),
                 grane[0]))
    kola.append(("B", gradi_grana(grane_podaci[1], maska_list),
                 grane[1]))
    kola.append(("PUNO", gradi_puno(
        grane_podaci, iste, maska_list, True),
        grane[0] + grane[1]))
    from qiskit import transpile
    from qiskit.transpiler import CouplingMap
    coupling = CouplingMap(edges)
    zapisi = []
    for ime, kolo, aktivni in kola:
        transpilirano = transpile(
            kolo,
            basis_gates=["cz", "sx", "rz", "x", "measure"],
            coupling_map=coupling,
            initial_layout=list(range(N)),
            optimization_level=1,
            seed_transpiler=418)
        brojac = cz_po_vezi(transpilirano)
        suma_cz = 0.0
        prezivljavanje_cz = 1.0
        najgore = []
        for veza, broj in brojac.items():
            greska = cz_mapa.get(veza)
            if greska is None:
                print("SEGMENT GRESKA FALI CZ", ime, veza)
                continue
            suma_cz = suma_cz + broj * greska
            prezivljavanje_cz = prezivljavanje_cz * \
                ((1.0 - greska) ** broj)
            najgore.append([veza[0], veza[1], broj, greska])
        najgore = sorted(najgore, key=lambda x: x[3],
                         reverse=True)[:5]
        suma_readout = 0.0
        prezivljavanje_readout = 1.0
        for v in aktivni:
            greska = readout.get(v, 0.0)
            suma_readout = suma_readout + greska
            prezivljavanje_readout = prezivljavanje_readout * \
                (1.0 - greska)
        prezivljavanje = prezivljavanje_cz * \
            prezivljavanje_readout
        zapis = {"kolo": ime,
                 "aktivnih": len(aktivni),
                 "cz": sum(brojac.values()),
                 "dubina": transpilirano.depth(),
                 "suma_cz_greske": suma_cz,
                 "suma_readout_greske": suma_readout,
                 "suma_ukupno": suma_cz + suma_readout,
                 "prezivljavanje_cz": prezivljavanje_cz,
                 "prezivljavanje_readout": prezivljavanje_readout,
                 "prezivljavanje_ukupno": prezivljavanje,
                 "najgore_cz_veze": najgore}
        zapisi.append(zapis)
        print("SEGMENT KOLO", ime,
              "aktivnih", len(aktivni),
              "cz", zapis["cz"],
              "dubina", zapis["dubina"],
              "suma cz greske", round(suma_cz, 6),
              "suma readout greske", round(suma_readout, 6),
              "suma ukupno", round(suma_cz + suma_readout, 6),
              "prezivljavanje ukupno",
              round(prezivljavanje, 6))
        for veza in najgore:
            print("SEGMENT NAJGORA CZ", ime,
                  "veza", veza[0], veza[1],
                  "broj", veza[2],
                  "greska", veza[3])
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "master_izbaceni": master["izbaceni"],
             "iste_grlo": iste,
             "kola": zapisi,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_suma_greske.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_suma_greske.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()