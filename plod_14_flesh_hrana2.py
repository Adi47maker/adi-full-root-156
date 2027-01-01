# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_flesh_hrana2.py MALI KUT POSLIJE BATCHA OGLEDALO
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
from plod_14_master41 import IZBACENI41

SEED = 418
BATCH = [8, 9, 143, 144]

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
    print("PLOD 14 FLESH HRANA2 MALI KUT POSLIJE BATCHA")
    pocetak = time.time()
    greske = []
    with open("plod_14_master41.json", encoding="utf-8") as f:
        master41 = json.load(f)
    print("SEGMENT VEZA MASTER41 kubita", master41.get("kubita"),
          "grane", master41.get("grane"),
          "vaga aktivna", master41.get("vaga_aktivna"))
    with open("plod_14_flesh_hrana.json", encoding="utf-8") as f:
        hrana1 = json.load(f)
    print("SEGMENT VEZA HRANA1 elemenata",
          len(hrana1.get("hrana", [])))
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
    izbaceni42 = sorted(IZBACENI41 + BATCH)
    kubiti_svi, veze = napravi_veze(
        edges, iste_za_veze, set(izbaceni42), cz_mapa)
    veze_kolo = copy.deepcopy(veze)
    for a, b in ZABRANJENE:
        if b in veze_kolo.get(a, []):
            veze_kolo[a].remove(b)
        if a in veze_kolo.get(b, []):
            veze_kolo[b].remove(a)
    grane = grane_od_veza(veze_kolo, kubiti_svi)
    aktivni = grane[0] + grane[1]
    print("SEGMENT POCETAK POSLIJE BATCHA kubita", len(aktivni),
          "grane", [len(g) for g in grane],
          "batch", BATCH,
          "korijeni", KORIJENI, "grlo", iste)
    if len(aktivni) != 72:
        greske.append("nije 72 poslije batcha")
    if len(grane) != 2:
        greske.append("grane nisu 2")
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
    dubina = {}
    red = deque()
    for k in KORIJENI:
        if k in aktivni:
            dubina[k] = 0
            red.append(k)
    while red:
        v = red.popleft()
        for u in veze_pune.get(v, []):
            if u not in dubina:
                dubina[u] = dubina[v] + 1
                red.append(u)
    glad_bit = {0: 0.0, 1: 0.0}
    broj_bit = {0: 0, 1: 0}
    for v in aktivni:
        glad_bit[maska[v]] += pritisak[v]
        broj_bit[maska[v]] += 1
    print("SEGMENT VAGA AKTIVNA bit0", broj_bit[0],
          "bit1", broj_bit[1])
    print("SEGMENT GLAD bit0", round(glad_bit[0], 6),
          "bit1", round(glad_bit[1], 6),
          "ukupno", round(glad_bit[0] + glad_bit[1], 6),
          "zivost", round(math.exp(
              -(glad_bit[0] + glad_bit[1])), 6))
    hrana = {}
    for v in aktivni:
        udio = pritisak[v] / glad_bit[maska[v]] \
            if glad_bit[maska[v]] > 0 else 0.0
        znak = 1.0 if maska[v] == 0 else -1.0
        hrana[v] = {
            "kubit": v, "bit": maska[v],
            "grana": "A" if v in grane[0] else "B",
            "otkucaj": dubina.get(v, -1),
            "pritisak": pritisak[v],
            "udio_hrane": udio,
            "kut_hrane": znak * math.pi * udio,
            "zivost": math.exp(-pritisak[v]),
            "grlo": v in grlo,
            "korijen": v in KORIJENI}
    zbir_udio = {0: 0.0, 1: 0.0}
    zbir_kut = {0: 0.0, 1: 0.0}
    for v in aktivni:
        zbir_udio[maska[v]] += hrana[v]["udio_hrane"]
        zbir_kut[maska[v]] += hrana[v]["kut_hrane"]
    print("SEGMENT VAGA HRANE bit0 udio",
          round(zbir_udio[0], 6),
          "bit1 udio", round(zbir_udio[1], 6),
          "jednaka", abs(zbir_udio[0] - zbir_udio[1]) < 1e-9)
    print("SEGMENT OGLEDALO KUT bit0 zbir",
          round(zbir_kut[0], 6),
          "bit1 zbir", round(zbir_kut[1], 6),
          "ukupno", round(zbir_kut[0] + zbir_kut[1], 6))
    rang = sorted(aktivni, key=lambda v: pritisak[v],
                  reverse=True)
    for i, v in enumerate(rang[:15]):
        h = hrana[v]
        print("SEGMENT HRANA RANG", i,
              "kubit", v, "bit", h["bit"],
              "grana", h["grana"],
              "otkucaj", h["otkucaj"],
              "pritisak", round(h["pritisak"], 6),
              "udio_hrane", round(h["udio_hrane"], 6),
              "kut_hrane", round(h["kut_hrane"], 6),
              "grlo", h["grlo"], "korijen", h["korijen"])
    for v in rang[-5:]:
        h = hrana[v]
        print("SEGMENT HRANA NAJMANJA kubit", v,
              "bit", h["bit"], "grana", h["grana"],
              "pritisak", round(h["pritisak"], 6),
              "kut_hrane", round(h["kut_hrane"], 6))
    otkucaji = {}
    for v in aktivni:
        otkucaji.setdefault(dubina.get(v, -1), []).append(v)
    for d in sorted(otkucaji):
        clanovi = otkucaji[d]
        print("SEGMENT HRANA OTKUCAJ", d,
              "kubita", len(clanovi),
              "pritisak", round(sum(pritisak[v]
                                    for v in clanovi), 6),
              "udio_hrane", round(sum(
                  hrana[v]["udio_hrane"] for v in clanovi), 6))
    for grana_ime, grana in [("A", grane[0]), ("B", grane[1])]:
        print("SEGMENT HRANA GRANA", grana_ime,
              "kubita", len(grana),
              "pritisak", round(sum(pritisak[v]
                                    for v in grana), 6),
              "udio_hrane", round(sum(
                  hrana[v]["udio_hrane"] for v in grana), 6))
    print("SEGMENT HRANA GRLO kubiti", sorted(set(grlo)),
          "pritisak", round(sum(pritisak[v]
                                for v in set(grlo)), 6),
          "udio_hrane", round(sum(
              hrana[v]["udio_hrane"] for v in set(grlo)), 6))
    print("SEGMENT HRANA KORIJENI", KORIJENI,
          "pritisak", round(sum(pritisak[v]
                                for v in KORIJENI), 6),
          "udio_hrane", round(sum(
              hrana[v]["udio_hrane"] for v in KORIJENI), 6))
    nahranjeni = [v for v in aktivni
                  if hrana[v]["udio_hrane"] > 0]
    print("SEGMENT NAHRANJENO elemenata", len(nahranjeni),
          "od", len(aktivni),
          "gladnih_ostalo", len(aktivni) - len(nahranjeni))
    if len(nahranjeni) != len(aktivni):
        greske.append("nisu svi nahranjeni")
    if broj_bit[0] != broj_bit[1]:
        greske.append("vaga bit nije jednaka")
    print("SEGMENT FLESH HRANA2 greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "batch": BATCH,
             "izbaceni42": izbaceni42,
             "kubita": len(aktivni),
             "grane": [len(g) for g in grane],
             "glad_bit": {str(k): v
                          for k, v in glad_bit.items()},
             "vaga_hrane": {str(k): v
                            for k, v in zbir_udio.items()},
             "ogledalo_kut": {str(k): v
                              for k, v in zbir_kut.items()},
             "hrana": [hrana[v] for v in sorted(aktivni)],
             "sha256_lanac": {
                 "master41_json":
                     sha256_fajl("plod_14_master41.json"),
                 "flesh_hrana_json":
                     sha256_fajl("plod_14_flesh_hrana.json")},
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_flesh_hrana2.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_flesh_hrana2.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()