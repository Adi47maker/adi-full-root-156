# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_tijelo_sirenje_traga.py PROSIRI TIJELO SVI SEGMENTI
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
    print("PLOD 14 TIJELO SIRENJE TRAGA SVI SEGMENTI")
    pocetak = time.time()
    greske = []
    with open("plod_14_master42.json", encoding="utf-8") as f:
        master42 = json.load(f)
    aktivni0 = master42["aktivni"]
    print("SEGMENT VEZA MASTER42 kubita", master42.get("kubita"),
          "grane", master42.get("grane"),
          "vaga", master42.get("vaga_aktivna"),
          "suma", master42.get("suma"),
          "prezivljavanje", master42.get("prezivljavanje"))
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
        edges, iste_za_veze, set(IZBACENI42), cz_mapa)
    veze_kolo = copy.deepcopy(veze)
    for a, b in ZABRANJENE:
        if b in veze_kolo.get(a, []):
            veze_kolo[a].remove(b)
        if a in veze_kolo.get(b, []):
            veze_kolo[b].remove(a)
    grane0 = grane_od_veza(veze_kolo, kubiti_svi)
    aktivni_skup = set(aktivni0)
    print("SEGMENT POCETAK kubita", len(aktivni0),
          "grane", [len(g) for g in grane0],
          "korijeni", KORIJENI, "grlo", iste)
    veze_pune = copy.deepcopy(veze_kolo)
    for a, b in iste:
        if b not in veze_pune.get(a, []):
            veze_pune.setdefault(a, []).append(b)
        if a not in veze_pune.get(b, []):
            veze_pune.setdefault(b, []).append(a)
    dubina = {}
    red = deque()
    for k in KORIJENI:
        if k in aktivni_skup:
            dubina[k] = 0
            red.append(k)
    while red:
        v = red.popleft()
        for u in veze_pune.get(v, []):
            if u not in dubina:
                dubina[u] = dubina[v] + 1
                red.append(u)
    kandidati = []
    for v in IZBACENI42:
        sus_a = sorted(u for u in susjedi[v] if u in grane0[0])
        sus_b = sorted(u for u in susjedi[v] if u in grane0[1])
        if not sus_a and not sus_b:
            continue
        cz_zbir = sum(
            cz_mapa.get(tuple(sorted((v, u))), 0.0)
            for u in sus_a + sus_b)
        pritisak = readout.get(v, 0.0) + cz_zbir / 2.0
        otkucaj_ulaz = min(
            [dubina[u] + 1 for u in sus_a + sus_b
             if u in dubina], default=-1)
        zapis_v = {
            "kubit": v, "bit": maska[v],
            "susjedi_A": sus_a, "susjedi_B": sus_b,
            "veza": len(sus_a) + len(sus_b),
            "preko_grla": bool(sus_a and sus_b),
            "pritisak": pritisak,
            "readout": readout.get(v),
            "cz_zbir": cz_zbir,
            "otkucaj_ulaz": otkucaj_ulaz}
        kandidati.append(zapis_v)
    kandidati.sort(key=lambda x: (-x["veza"], x["pritisak"]))
    print("SEGMENT KANDIDATI POVRATKA ukupno", len(kandidati),
          "bit0", len([k for k in kandidati if k["bit"] == 0]),
          "bit1", len([k for k in kandidati if k["bit"] == 1]),
          "preko_grla", len([k for k in kandidati
                             if k["preko_grla"]]))
    for i, k in enumerate(kandidati[:15]):
        print("SEGMENT POVRATAK RANG", i, k)
    parovi = []
    for k0 in [k for k in kandidati if k["bit"] == 0]:
        for k1 in [k for k in kandidati if k["bit"] == 1]:
            grana_a = len(grane0[0]) \
                + (1 if k0["susjedi_A"] and not k0["susjedi_B"]
                   else 0) \
                + (1 if k1["susjedi_A"] and not k1["susjedi_B"]
                   else 0)
            grana_b = len(grane0[1]) \
                + (1 if k0["susjedi_B"] and not k0["susjedi_A"]
                   else 0) \
                + (1 if k1["susjedi_B"] and not k1["susjedi_A"]
                   else 0)
            parovi.append({
                "par_povratka": [k0["kubit"], k1["kubit"]],
                "veza_ukupno": k0["veza"] + k1["veza"],
                "preko_grla": int(k0["preko_grla"])
                + int(k1["preko_grla"]),
                "pritisak_zbir": k0["pritisak"]
                + k1["pritisak"],
                "readout_zbir": (k0["readout"] or 0)
                + (k1["readout"] or 0),
                "otkucaji_ulaz": [k0["otkucaj_ulaz"],
                                  k1["otkucaj_ulaz"]],
                "grane_poslije": [grana_a, grana_b],
                "kubita_poslije": len(aktivni0) + 2,
                "vaga_poslije": [37, 0, 37]})
    parovi.sort(key=lambda x: (-x["preko_grla"],
                               -x["veza_ukupno"],
                               x["pritisak_zbir"]))
    print("SEGMENT PAROVI SIRENJA ukupno", len(parovi))
    for i, p in enumerate(parovi[:10]):
        print("SEGMENT SIRENJE RANG", i,
              "par", p["par_povratka"],
              "veza", p["veza_ukupno"],
              "preko_grla", p["preko_grla"],
              "pritisak_zbir", round(p["pritisak_zbir"], 6),
              "readout_zbir", round(p["readout_zbir"], 6),
              "otkucaji", p["otkucaji_ulaz"],
              "grane_poslije", p["grane_poslije"],
              "vaga", p["vaga_poslije"])
    segmenti = {
        "tijelo_kubita": len(aktivni0),
        "grane": [len(g) for g in grane0],
        "grlo_veza": len(iste),
        "korijeni": KORIJENI,
        "otkucaja": len(set(dubina.values())),
        "dubina_max": max(dubina.values()) if dubina else None,
        "kandidata_povratka": len(kandidati),
        "parova_sirenja": len(parovi)}
    print("SEGMENT SEGMENTI POSTOJANJA", segmenti)
    if not parovi:
        greske.append("nema para sirenja")
    print("SEGMENT SIRENJE TRAGA greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "segmenti": segmenti,
             "kandidati_top15": kandidati[:15],
             "parovi_sirenja_top10": parovi[:10],
             "sha256_lanac": {
                 "master42_json":
                     sha256_fajl("plod_14_master42.json")},
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_tijelo_sirenje_traga.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_tijelo_sirenje_traga.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()