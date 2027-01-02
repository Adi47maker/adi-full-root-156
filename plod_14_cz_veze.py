# plod_14_cz_veze.py qp=1
# FULL ROOT PLOD 14 CZ PO VEZI NIVO 1 PREMA NIVO 3 GDJE SE GUBE 4 CZ
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze, stablo_grane
from plod_14_puno_barrier import gradi_puno

N = 156

def cz_po_vezi(kolo):
    brojac = {}
    for uputa in kolo.data:
        if uputa.operation.name != "cz":
            continue
        a = kolo.find_bit(uputa.qubits[0]).index
        b = kolo.find_bit(uputa.qubits[1]).index
        kljuc = tuple(sorted([a, b]))
        brojac[kljuc] = brojac.get(kljuc, 0) + 1
    return brojac

def main():
    print("FULL ROOT PLOD 14 CZ PO VEZI NIVO 1 PREMA NIVO 3")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 CZ VEZE qp=1")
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
    from qiskit import transpile
    from qiskit.transpiler import CouplingMap
    coupling = CouplingMap(edges)
    kolo = gradi_puno(grane_podaci, iste, maska_list, True)
    brojaci = {}
    for nivo in [1, 3]:
        transpilirano = transpile(
            kolo,
            basis_gates=["cz", "sx", "rz", "x", "measure"],
            coupling_map=coupling,
            initial_layout=list(range(N)),
            optimization_level=nivo,
            seed_transpiler=418)
        brojac = cz_po_vezi(transpilirano)
        brojaci[nivo] = brojac
        ukupno = 0
        for vrijednost in brojac.values():
            ukupno = ukupno + vrijednost
        print("SEGMENT NIVO", nivo,
              "dubina", transpilirano.depth(),
              "cz ukupno", ukupno,
              "veza sa cz", len(brojac))
        for a, b in iste:
            kljuc = tuple(sorted([a, b]))
            print("SEGMENT NIVO", nivo,
                  "grlo veza", a, b,
                  "cz broj", brojac.get(kljuc, 0))
    sve_veze = sorted(set(list(brojaci[1].keys())
                          + list(brojaci[3].keys())))
    razlike = []
    for kljuc in sve_veze:
        broj1 = brojaci[1].get(kljuc, 0)
        broj3 = brojaci[3].get(kljuc, 0)
        if broj1 != broj3:
            je_grlo = [kljuc[0], kljuc[1]] in iste or \
                      [kljuc[1], kljuc[0]] in iste
            razlike.append({"veza": [kljuc[0], kljuc[1]],
                            "cz_nivo1": broj1,
                            "cz_nivo3": broj3,
                            "razlika": broj3 - broj1,
                            "je_grlo": je_grlo,
                            "bitovi": [maska_list[kljuc[0]],
                                       maska_list[kljuc[1]]]})
            print("SEGMENT RAZLIKA veza", kljuc,
                  "cz nivo1", broj1,
                  "cz nivo3", broj3,
                  "razlika", broj3 - broj1,
                  "je grlo", je_grlo,
                  "bitovi", maska_list[kljuc[0]],
                  maska_list[kljuc[1]])
    print("SEGMENT RAZLIKE UKUPNO", len(razlike))
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "master_izbaceni": master["izbaceni"],
             "iste_grlo": iste,
             "razlike": razlike,
             "pravilo": "svaka greska ispravlja promatra razradjuje nadogradjuje",
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_cz_veze.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_cz_veze.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()