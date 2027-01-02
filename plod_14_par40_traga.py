# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_par40_traga.py CIJELI PAROVI PRITISAK POGLED UNAPRIJED
import json
import hashlib
import time
import copy
import math
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze
from plod_14_tezinsko_stablo import KORIJENI
from plod_14_master4 import ZABRANJENE
from plod_14_master42 import IZBACENI42

SEED = 418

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
    print("PLOD 14 PAR40 TRAGA PRITISAK POGLED UNAPRIJED")
    pocetak = time.time()
    greske = []
    with open("plod_14_master42.json", encoding="utf-8") as f:
        master42 = json.load(f)
    print("SEGMENT VEZA MASTER42 kubita", master42.get("kubita"),
          "grane", master42.get("grane"),
          "vaga", master42.get("vaga_aktivna"),
          "suma", master42.get("suma"))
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
    kubiti_svi, veze = napravi_veze(
        edges, iste_za_veze, set(IZBACENI42), cz_mapa)
    veze_kolo = copy.deepcopy(veze)
    for a, b in ZABRANJENE:
        if b in veze_kolo.get(a, []):
            veze_kolo[a].remove(b)
        if a in veze_kolo.get(b, []):
            veze_kolo[b].remove(a)
    grane0 = grane_od_veza(veze_kolo, kubiti_svi)
    aktivni0 = grane0[0] + grane0[1]
    print("SEGMENT POCETAK kubita", len(aktivni0),
          "grane", [len(g) for g in grane0],
          "korijeni", KORIJENI, "grlo", iste)
    veze_pune = copy.deepcopy(veze_kolo)
    for a, b in iste:
        if b not in veze_pune.get(a, []):
            veze_pune.setdefault(a, []).append(b)
        if a not in veze_pune.get(b, []):
            veze_pune.setdefault(b, []).append(a)
    pritisak = {}
    for v in aktivni0:
        cz_zbir = sum(
            cz_mapa.get(tuple(sorted((v, u))), 0.0)
            for u in veze_pune.get(v, []))
        pritisak[v] = readout.get(v, 0.0) + cz_zbir / 2.0

    def grane_za(ostali):
        ostali_skup = set(ostali)
        veze_f = {v: [u for u in veze_kolo.get(v, [])
                      if u in ostali_skup] for v in ostali}
        return grane_od_veza(veze_f, ostali)

    def grupa_od(grane, a, b):
        ga = "A" if a in grane[0] else "B"
        gb = "A" if b in grane[0] else "B"
        return ga + gb

    def svi_parovi(aktivni, grane, ocekivano):
        bit0 = [v for v in aktivni if maska[v] == 0
                and v not in grlo and v not in KORIJENI]
        bit1 = [v for v in aktivni if maska[v] == 1
                and v not in grlo and v not in KORIJENI]
        cijeli = []
        odbijeno = {}
        for a in bit0:
            for b in bit1:
                ostali = [x for x in aktivni
                          if x != a and x != b]
                g = grane_za(ostali)
                if len(g) != 2:
                    kljuc = "grana_broj_" + str(len(g))
                    odbijeno[kljuc] = odbijeno.get(kljuc, 0) + 1
                    continue
                if len(g[0]) + len(g[1]) != ocekivano:
                    odbijeno["kubita"] = \
                        odbijeno.get("kubita", 0) + 1
                    continue
                cijeli.append({
                    "par": [a, b],
                    "grupa": grupa_od(grane, a, b),
                    "grane": [len(g[0]), len(g[1])],
                    "pritisak_zbir": pritisak.get(a, 0.0)
                    + pritisak.get(b, 0.0),
                    "readout_zbir": readout.get(a, 0.0)
                    + readout.get(b, 0.0),
                    "ostali": ostali,
                    "grane_lista": g})
        cijeli.sort(key=lambda x: x["pritisak_zbir"],
                    reverse=True)
        return cijeli, odbijeno

    parovi, odbijeno = svi_parovi(aktivni0, grane0, 70)
    print("SEGMENT PAR40 cijelih", len(parovi),
          "odbijeno", odbijeno)
    rezultati = []
    for i, p in enumerate(parovi):
        sljedeci, odbijeno2 = svi_parovi(
            p["ostali"], p["grane_lista"], 68)
        zapis_p = {
            "rang": i, "par": p["par"], "grupa": p["grupa"],
            "grane": p["grane"],
            "pritisak_zbir": p["pritisak_zbir"],
            "readout_zbir": p["readout_zbir"],
            "par41_cijelih": len(sljedeci),
            "par41_najbolji": (
                {"par": sljedeci[0]["par"],
                 "grupa": sljedeci[0]["grupa"],
                 "pritisak_zbir":
                     sljedeci[0]["pritisak_zbir"]}
                if sljedeci else None)}
        rezultati.append(zapis_p)
        print("SEGMENT PAR40 RANG", i,
              "par", p["par"], "grupa", p["grupa"],
              "grane", p["grane"],
              "pritisak_zbir", round(p["pritisak_zbir"], 6),
              "readout_zbir", round(p["readout_zbir"], 6),
              "par41_cijelih", len(sljedeci),
              "par41_najbolji",
              zapis_p["par41_najbolji"])
    if not parovi:
        greske.append("nema cijelog para par40")
    print("SEGMENT PAR40 TRAGA greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "par40_cijelih": len(parovi),
             "parovi": rezultati,
             "sha256_lanac": {
                 "master42_json":
                     sha256_fajl("plod_14_master42.json"),
                 "master42_ogledalo_json": sha256_fajl(
                     "plod_14_master42_ogledalo.json")},
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_par40_traga.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_par40_traga.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()