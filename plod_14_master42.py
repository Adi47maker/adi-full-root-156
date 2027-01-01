# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_master42.py DIZE SE IZ MRTVIH KOLO S HRANOM
import json
import hashlib
import time
import copy
import math
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze
from plod_14_tezinsko_stablo import KORIJENI
from plod_14_master4 import ZABRANJENE
from plod_14_master41 import IZBACENI41
from qiskit import QuantumCircuit

SEED = 418
BATCH = [8, 9, 143, 144]
IZBACENI42 = sorted(IZBACENI41 + BATCH)

def sha256_tekst(tekst):
    return hashlib.sha256(tekst.encode("utf-8")).hexdigest()

def sha256_fajl(ime):
    try:
        with open(ime, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except FileNotFoundError:
        return None

def main():
    print("FULL ROOT QVANTUM 0101/1010")
    print("seed 418 vaga 78|0|78")
    print("qp = 1")
    print("PLOD 14 MASTER42 DIZE SE IZ MRTVIH")
    pocetak = time.time()
    greske = []
    with open("plod_14_master41.json", encoding="utf-8") as f:
        master41 = json.load(f)
    print("SEGMENT VEZA MASTER41 kubita", master41.get("kubita"),
          "grane", master41.get("grane"))
    with open("plod_14_flesh_hrana2.json", encoding="utf-8") as f:
        hrana_zapis = json.load(f)
    hrana = {h["kubit"]: h for h in hrana_zapis["hrana"]}
    print("SEGMENT VEZA HRANA2 elemenata", len(hrana),
          "kubita", hrana_zapis.get("kubita"),
          "grane", hrana_zapis.get("grane"))
    with open("plod_14_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska = plod["maska"]
    iste = plod["iste_veze"]
    iste_za_veze = set()
    for a, b in iste:
        iste_za_veze.add((a, b))
        iste_za_veze.add((b, a))
    with open("kalibracija_ibm_kingston.json",
              encoding="utf-8") as f:
        kalibracija = json.load(f)
    cz_mapa = {}
    for kljuc, vrijednost in kalibracija["cz_greska"].items():
        a, b = [int(x) for x in str(kljuc).split("-")]
        cz_mapa[tuple(sorted((a, b)))] = vrijednost
    readout = {}
    for kljuc, vrijednost in kalibracija["kubiti"].items():
        if isinstance(vrijednost.get("readout"), (int, float)):
            readout[int(kljuc)] = vrijednost["readout"]
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    edges = None
    for backend in zapis_graf["backendi"]:
        ime = backend.get("ime") or backend.get("cip") \
            or backend.get("backend") or "backend"
        if "kingston" in str(ime):
            edges = [(e[0], e[1]) for e in backend["edges"]]
    if edges is None:
        edges = [(e[0], e[1])
                 for e in zapis_graf["backendi"][0]["edges"]]
        greske.append("kingston nije nadjen")
    kubiti_svi, veze = napravi_veze(
        edges, iste_za_veze, set(IZBACENI42), cz_mapa)
    veze_kolo = copy.deepcopy(veze)
    for a, b in ZABRANJENE:
        if b in veze_kolo.get(a, []):
            veze_kolo[a].remove(b)
        if a in veze_kolo.get(b, []):
            veze_kolo[b].remove(a)
    grane = grane_od_veza(veze_kolo, kubiti_svi)
    aktivni = sorted(grane[0] + grane[1])
    indeks = {v: i for i, v in enumerate(aktivni)}
    print("SEGMENT TIJELO kubita", len(aktivni),
          "grane", [len(g) for g in grane],
          "korijeni", KORIJENI, "grlo", iste)
    bit0 = [v for v in aktivni if maska[v] == 0]
    bit1 = [v for v in aktivni if maska[v] == 1]
    print("SEGMENT VAGA bit0", len(bit0), "bit1", len(bit1),
          "vaga aktivna", str(len(bit0)) + "|0|"
          + str(len(bit1)))
    if len(aktivni) != 72:
        greske.append("nije 72")
    if len(bit0) != len(bit1):
        greske.append("vaga nije jednaka")
    if set(aktivni) != set(hrana.keys()):
        greske.append("hrana ne pokriva tijelo")
    cz_veze = set()
    for a in veze_kolo:
        for b in veze_kolo[a]:
            if a in indeks and b in indeks:
                cz_veze.add(tuple(sorted((a, b))))
    for a, b in iste:
        cz_veze.add(tuple(sorted((a, b))))
    cz_veze = sorted(cz_veze)
    suma_cz = sum(cz_mapa.get(v, 0.0) for v in cz_veze)
    suma_readout = sum(readout.get(v, 0.0) for v in aktivni)
    suma = suma_cz + suma_readout
    print("SEGMENT SUMA cz_broj", len(cz_veze),
          "suma_cz", round(suma_cz, 6),
          "suma_readout", round(suma_readout, 6),
          "suma", round(suma, 6),
          "prezivljavanje", round(math.exp(-suma), 6))
    qc = QuantumCircuit(len(aktivni), len(aktivni))
    for v in bit1:
        qc.x(indeks[v])
    qc.barrier()
    for v in aktivni:
        qc.h(indeks[v])
    for v in aktivni:
        qc.rz(hrana[v]["kut_hrane"], indeks[v])
    qc.barrier()
    for a, b in cz_veze:
        qc.cz(indeks[a], indeks[b])
    qc.barrier()
    for v in aktivni:
        qc.rz(-hrana[v]["kut_hrane"], indeks[v])
    for v in aktivni:
        qc.h(indeks[v])
    qc.barrier()
    for v in aktivni:
        qc.measure(indeks[v], indeks[v])
    vrata = dict(qc.count_ops())
    print("SEGMENT KOLO dubina", qc.depth(),
          "vrata", vrata,
          "ukupno_vrata", sum(vrata.values()))
    zbir_kut0 = sum(hrana[v]["kut_hrane"] for v in bit0)
    zbir_kut1 = sum(hrana[v]["kut_hrane"] for v in bit1)
    print("SEGMENT OGLEDALO kut bit0", round(zbir_kut0, 6),
          "bit1", round(zbir_kut1, 6),
          "ukupno", round(zbir_kut0 + zbir_kut1, 6))
    print("SEGMENT HAMMING ocekivano", len(bit1),
          "uzorak 0101/1010")
    print("SEGMENT MASTER42 greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "master": 42,
             "batch": BATCH,
             "izbaceni42": IZBACENI42,
             "aktivni": aktivni,
             "kubita": len(aktivni),
             "grane": [len(g) for g in grane],
             "vaga_aktivna": [len(bit0), 0, len(bit1)],
             "grlo": iste,
             "korijeni": KORIJENI,
             "cz_broj": len(cz_veze),
             "cz_veze": [list(v) for v in cz_veze],
             "suma_cz": suma_cz,
             "suma_readout": suma_readout,
             "suma": suma,
             "prezivljavanje": math.exp(-suma),
             "dubina": qc.depth(),
             "vrata": vrata,
             "ogledalo_kut": [zbir_kut0, zbir_kut1],
             "hamming_ocekivano": len(bit1),
             "sha256_lanac": {
                 "master41_json":
                     sha256_fajl("plod_14_master41.json"),
                 "flesh_hrana2_json":
                     sha256_fajl("plod_14_flesh_hrana2.json")},
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_master42.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_master42.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()