# plod_14_master3.py qp=1
# FULL ROOT PLOD 14 MASTER3 VAGA7575 A B PUNO NIVO1 LOKALNI DOKAZ
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze, stablo_grane
from plod_14_puno_barrier import gradi_puno
from plod_14_puno_nivo1 import gradi_grana
from plod_14_cz_veze import cz_po_vezi
from plod_14_lokalni_dokaz2 import dozvoljeni_kolo
from plod_14_bez111112 import suma_kola

N = 156
SHOTS = 20000
IZBACENI = [107, 112, 113, 120, 121, 146]

def main():
    print("FULL ROOT PLOD 14 MASTER3 VAGA7575")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 MASTER3 qp=1")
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
    velicine = [len(g) for g in grane]
    aktivni = grane[0] + grane[1]
    vaga_nula = sum(1 for v in aktivni if maska_list[v] == 0)
    vaga_jedan = sum(1 for v in aktivni if maska_list[v] == 1)
    print("SEGMENT MASTER3 izbaceni", IZBACENI,
          "kubita", len(aktivni),
          "vaga nula", vaga_nula,
          "jedan", vaga_jedan,
          "grane", velicine,
          "iste grlo", iste)
    grane_podaci = []
    for redni in range(2):
        jak, veze_stabla = stablo_grane(
            veze, cz_mapa, grane[redni], grlo, readout)
        print("SEGMENT GRANA", redni,
              "velicina", len(grane[redni]),
              "jak kubit", jak,
              "veza stabla", len(veze_stabla))
        grane_podaci.append((jak, veze_stabla, grane[redni]))
    kola = []
    kola.append(("A", gradi_grana(grane_podaci[0], maska_list),
                 grane[0], 77))
    kola.append(("B", gradi_grana(grane_podaci[1], maska_list),
                 grane[1], 71))
    kola.append(("PUNO", gradi_puno(
        grane_podaci, iste, maska_list, True),
        aktivni, 152))
    from qiskit import transpile
    from qiskit.transpiler import CouplingMap
    from qiskit_aer import AerSimulator
    coupling = CouplingMap(edges)
    simulator = AerSimulator(method="stabilizer")
    zapisi = []
    for ime, kolo, aktivni_kolo, ocekivani_cz in kola:
        transpilirano = transpile(
            kolo,
            basis_gates=["cz", "sx", "rz", "x", "measure"],
            coupling_map=coupling,
            initial_layout=list(range(N)),
            optimization_level=1,
            seed_transpiler=418)
        vrata = dict(transpilirano.count_ops())
        brojac = cz_po_vezi(transpilirano)
        grlo_brojevi = []
        for a, b in iste:
            kljuc = tuple(sorted([a, b]))
            grlo_brojevi.append(brojac.get(kljuc, 0))
        mjerenje = suma_kola(kolo, aktivni_kolo, edges,
                             cz_mapa, readout)
        dozvoljeni = dozvoljeni_kolo(ime, maska_list, grane)
        brojanja = simulator.run(
            kolo, shots=SHOTS).result().get_counts()
        dobri = sum(broj for izlaz, broj in brojanja.items()
                    if izlaz in dozvoljeni)
        zapis = {"kolo": ime, "nivo": 1,
                 "dubina": transpilirano.depth(),
                 "cz": vrata.get("cz", 0),
                 "ocekivani_cz": ocekivani_cz,
                 "swap": vrata.get("swap", 0),
                 "grlo_cz_brojevi": grlo_brojevi,
                 "suma_ukupno": mjerenje["suma_ukupno"],
                 "prezivljavanje":
                     mjerenje["prezivljavanje_ukupno"],
                 "shots": SHOTS,
                 "razlicitih_izlaza": len(brojanja),
                 "dobri": dobri,
                 "postotak_dobri":
                     round(100.0 * dobri / SHOTS, 3)}
        zapis["posteno"] = (
            zapis["cz"] == ocekivani_cz
            and zapis["swap"] == 0
            and dobri == SHOTS
            and (ime != "PUNO"
                 or grlo_brojevi == [1, 1, 1, 1]))
        zapisi.append(zapis)
        print("SEGMENT KOLO", ime,
              "nivo 1 dubina", zapis["dubina"],
              "cz", zapis["cz"],
              "ocekivani cz", ocekivani_cz,
              "swap", zapis["swap"],
              "grlo cz brojevi", grlo_brojevi,
              "suma ukupno", round(zapis["suma_ukupno"], 6),
              "prezivljavanje",
              round(zapis["prezivljavanje"], 6),
              "lokalni dobri", dobri,
              "postotak", zapis["postotak_dobri"],
              "posteno", zapis["posteno"])
    sve_posteno = all(z["posteno"] for z in zapisi)
    print("SEGMENT MASTER3 sve posteno", sve_posteno,
          "vaga", vaga_nula, vaga_jedan)
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "master3_izbaceni": IZBACENI,
             "kubita": len(aktivni),
             "vaga_nula": vaga_nula,
             "vaga_jedan": vaga_jedan,
             "grane": velicine,
             "jaki": [grane_podaci[0][0], grane_podaci[1][0]],
             "iste_grlo": iste,
             "kola": zapisi,
             "sve_posteno": sve_posteno,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_master3.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_master3.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()