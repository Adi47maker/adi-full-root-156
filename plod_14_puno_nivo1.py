# plod_14_puno_nivo1.py qp=1
# FULL ROOT PLOD 14 PUNO NIVO1 ISPRAVKA GRLO CZ OSTAJE A B PUNO ISTO MJERILO
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze, stablo_grane
from plod_14_puno_barrier import gradi_puno
from plod_14_cz_veze import cz_po_vezi

N = 156

def gradi_grana(grana_podatak, maska_list):
    from qiskit import QuantumCircuit
    kolo = QuantumCircuit(N, N)
    jak, veze_stabla, grana = grana_podatak
    kolo.h(jak)
    for a, b in veze_stabla:
        kolo.cx(a, b)
    for v in grana:
        if maska_list[v] == 1:
            kolo.x(v)
    kolo.measure(range(N), range(N))
    return kolo

def main():
    print("FULL ROOT PLOD 14 PUNO NIVO1 ISPRAVKA GRLO CZ OSTAJE")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 PUNO NIVO1 qp=1")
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
    kola.append(("A", gradi_grana(grane_podaci[0], maska_list), 79))
    kola.append(("B", gradi_grana(grane_podaci[1], maska_list), 71))
    kola.append(("PUNO", gradi_puno(
        grane_podaci, iste, maska_list, True), 154))
    from qiskit import transpile
    from qiskit.transpiler import CouplingMap
    coupling = CouplingMap(edges)
    zapisi = []
    for ime, kolo, ocekivani_cz in kola:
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
        zapis = {"kolo": ime, "nivo": 1,
                 "dubina_prije": kolo.depth(),
                 "dubina_poslije": transpilirano.depth(),
                 "vrata_poslije": vrata,
                 "cz": vrata.get("cz", 0),
                 "ocekivani_cz": ocekivani_cz,
                 "swap": vrata.get("swap", 0),
                 "grlo_cz_brojevi": grlo_brojevi}
        zapis["posteno"] = (
            zapis["cz"] == ocekivani_cz
            and zapis["swap"] == 0
            and (ime != "PUNO" or grlo_brojevi == [1, 1, 1, 1]))
        zapisi.append(zapis)
        print("SEGMENT KOLO", ime,
              "nivo 1 dubina prije", zapis["dubina_prije"],
              "dubina poslije", zapis["dubina_poslije"],
              "cz", zapis["cz"],
              "ocekivani cz", ocekivani_cz,
              "swap", zapis["swap"],
              "grlo cz brojevi", grlo_brojevi,
              "posteno", zapis["posteno"])
    sve_posteno = True
    for zapis in zapisi:
        if not zapis["posteno"]:
            sve_posteno = False
    print("SEGMENT ISPRAVKA GRESKA NIVO3 GRLO",
          "zakljucano nivo1 sve posteno", sve_posteno)
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "master_izbaceni": master["izbaceni"],
             "iste_grlo": iste,
             "nivo_zakljucan": 1,
             "kola": zapisi,
             "sve_posteno": sve_posteno,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_puno_nivo1.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_puno_nivo1.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()