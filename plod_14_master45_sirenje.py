# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_master45_sirenje.py DJECA BOLJA OD RODITELJA
import json
import hashlib
import time
import copy
import math
from collections import deque
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze
from plod_14_tezinsko_stablo import KORIJENI
from plod_14_master4 import ZABRANJENE
from plod_14_master44_sirenje import IZBACENI44
from qiskit import QuantumCircuit

SEED = 418
POVRATAK = [40, 122]
IZBACENI45 = sorted([v for v in IZBACENI44
                      if v not in POVRATAK])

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
    print("PLOD 14 MASTER45 SIRENJE DJECA BOLJA OD RODITELJA")
    pocetak = time.time()
    greske = []
    with open("plod_14_master44_sirenje.json",
              encoding="utf-8") as f:
        master44 = json.load(f)
    print("SEGMENT VEZA MASTER44 kubita", master44.get("kubita"),
          "grane", master44.get("grane"),
          "suma", master44.get("suma"))
    with open("plod_14_roditelji_djeca.json",
              encoding="utf-8") as f:
        porodica_zapis = json.load(f)
    print("SEGMENT VEZA RODITELJI listovi",
          porodica_zapis.get("listovi"))
    with open("plod_14_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska = plod["maska"]
    iste = plod["iste_veze"]
    grlo = []
    iste_za_veze = set()
    for a, b in iste:
        iste_za_veze.add((a, b))
        iste_za_veze.add((b, a))
        grlo.append(a)
        grlo.append(b)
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
    susjedi = {v: set() for v in range(156)}
    for a, b in edges:
        susjedi[a].add(b)
        susjedi[b].add(a)
    kubiti_svi, veze = napravi_veze(
        edges, iste_za_veze, set(IZBACENI45), cz_mapa)
    veze_kolo = copy.deepcopy(veze)
    for a, b in ZABRANJENE:
        if b in veze_kolo.get(a, []):
            veze_kolo[a].remove(b)
        if a in veze_kolo.get(b, []):
            veze_kolo[b].remove(a)
    grane = grane_od_veza(veze_kolo, kubiti_svi)
    aktivni = sorted(grane[0] + grane[1]) \
        if len(grane) >= 2 else sorted(kubiti_svi)
    indeks = {v: i for i, v in enumerate(aktivni)}
    print("SEGMENT TIJELO kubita", len(aktivni),
          "grane", [len(g) for g in grane],
          "povratak djeca", POVRATAK,
          "korijeni", KORIJENI, "grlo", iste)
    bit0 = [v for v in aktivni if maska[v] == 0]
    bit1 = [v for v in aktivni if maska[v] == 1]
    print("SEGMENT VAGA bit0", len(bit0), "bit1", len(bit1),
          "vaga aktivna", str(len(bit0)) + "|0|"
          + str(len(bit1)))
    if len(aktivni) != 76:
        greske.append("nije 76")
    if len(grane) != 2:
        greske.append("grane nisu 2")
    if len(bit0) != len(bit1):
        greske.append("vaga nije jednaka")
    veze_pune = copy.deepcopy(veze_kolo)
    for a, b in iste:
        if b not in veze_pune.get(a, []):
            veze_pune.setdefault(a, []).append(b)
        if a not in veze_pune.get(b, []):
            veze_pune.setdefault(b, []).append(a)
    pritisak = {}
    for v in aktivni:
        cz_zbir = sum(
            cz_mapa.get(tuple(sorted((v, u))), 0.0)
            for u in veze_pune.get(v, []))
        pritisak[v] = readout.get(v, 0.0) + cz_zbir / 2.0
    roditelj = {}
    generacija = {}
    porodica = {}
    red = deque()
    for k in KORIJENI:
        roditelj[k] = None
        generacija[k] = 0
        porodica[k] = k
        red.append(k)
    while red:
        v = red.popleft()
        for u in sorted(veze_pune.get(v, [])):
            if u not in generacija:
                roditelj[u] = v
                generacija[u] = generacija[v] + 1
                porodica[u] = porodica[v]
                red.append(u)
    djeca = {v: [] for v in aktivni}
    for v in aktivni:
        if roditelj.get(v) is not None:
            djeca[roditelj[v]].append(v)
    for v in POVRATAK:
        r = roditelj.get(v)
        loza = []
        x = v
        while x is not None:
            loza.append(x)
            x = roditelj.get(x)
        print("SEGMENT DIJETE kubit", v, "bit", maska[v],
              "roditelj", r,
              "generacija", generacija.get(v),
              "porodica", porodica.get(v),
              "loza", loza,
              "pritisak_dijete", round(pritisak[v], 6),
              "pritisak_roditelj",
              round(pritisak[r], 6) if r is not None else None,
              "bolje_od_roditelja",
              pritisak[v] < pritisak[r]
              if r is not None else None,
              "readout_dijete", readout.get(v),
              "readout_roditelj",
              readout.get(r) if r is not None else None)
    listovi = [v for v in aktivni if not djeca[v]]
    print("SEGMENT LISTOVI", len(listovi), sorted(listovi))
    glad_bit = {0: 0.0, 1: 0.0}
    for v in aktivni:
        glad_bit[maska[v]] += pritisak[v]
    hrana = {}
    for v in aktivni:
        udio = pritisak[v] / glad_bit[maska[v]] \
            if glad_bit[maska[v]] > 0 else 0.0
        znak = 1.0 if maska[v] == 0 else -1.0
        hrana[v] = {
            "kubit": v, "bit": maska[v],
            "grana": "A" if v in grane[0] else "B",
            "generacija": generacija.get(v, -1),
            "roditelj": roditelj.get(v),
            "porodica": porodica.get(v),
            "pritisak": pritisak[v],
            "udio_hrane": udio,
            "kut_hrane": znak * math.pi * udio,
            "grlo": v in grlo,
            "korijen": v in KORIJENI,
            "novo_dijete": v in POVRATAK}
    nahranjeni = [v for v in aktivni
                  if hrana[v]["udio_hrane"] > 0]
    print("SEGMENT NAHRANJENO", len(nahranjeni),
          "od", len(aktivni))
    if len(nahranjeni) != len(aktivni):
        greske.append("nisu svi nahranjeni")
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
    hamming_ld = sum(maska[v] for v in aktivni)
    hamming_dl = sum(maska[v] for v in reversed(aktivni))
    hamming_okrenut = sum(1 - maska[v] for v in aktivni)
    kut_ld = sum(hrana[v]["kut_hrane"] for v in aktivni)
    kut_dl = sum(hrana[v]["kut_hrane"]
                 for v in reversed(aktivni))
    print("SEGMENT OGLEDALO hamming", hamming_ld,
          hamming_dl, hamming_okrenut,
          "kut", round(kut_ld, 6), round(kut_dl, 6))
    if not (hamming_ld == hamming_dl == hamming_okrenut):
        greske.append("hamming ogledalo razlicito")
    if abs(kut_ld) > 1e-9 or abs(kut_dl) > 1e-9:
        greske.append("kut ogledalo nije 0")
    zakljucano = len(greske) == 0
    print("SEGMENT MASTER45 SIRENJE zakljucano", zakljucano,
          "greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "master": 45, "povratak": POVRATAK,
             "izbaceni45": IZBACENI45,
             "aktivni": aktivni,
             "kubita": len(aktivni),
             "grane": [len(g) for g in grane],
             "vaga_aktivna": [len(bit0), 0, len(bit1)],
             "grlo": iste, "korijeni": KORIJENI,
             "hrana": [hrana[v] for v in aktivni],
             "roditelj": {str(k): v
                          for k, v in roditelj.items()},
             "djeca": {str(k): v for k, v in djeca.items()},
             "listovi": sorted(listovi),
             "cz_broj": len(cz_veze),
             "cz_veze": [list(v) for v in cz_veze],
             "suma_cz": suma_cz,
             "suma_readout": suma_readout,
             "suma": suma,
             "prezivljavanje": math.exp(-suma),
             "dubina": qc.depth(), "vrata": vrata,
             "hamming": [hamming_ld, hamming_dl,
                         hamming_okrenut],
             "zakljucano": zakljucano,
             "sha256_lanac": {
                 "master44_sirenje_json": sha256_fajl(
                     "plod_14_master44_sirenje.json"),
                 "sirenje2_traga_json": sha256_fajl(
                     "plod_14_sirenje2_traga.json"),
                 "roditelji_djeca_json": sha256_fajl(
                     "plod_14_roditelji_djeca.json")},
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_master45_sirenje.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_master45_sirenje.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()