# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_flesh_reanimacija.py PRITISAK OTKUCAJI SUM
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
    print("PLOD 14 FLESH REANIMACIJA PRITISAK OTKUCAJI SUM")
    pocetak = time.time()
    greske = []
    with open("plod_14_master41.json", encoding="utf-8") as f:
        master41 = json.load(f)
    print("SEGMENT VEZA MASTER41 kubita", master41.get("kubita"),
          "grane", master41.get("grane"),
          "vaga aktivna", master41.get("vaga_aktivna"))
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
        edges, iste_za_veze, set(IZBACENI41), cz_mapa)
    veze_kolo = copy.deepcopy(veze)
    for a, b in ZABRANJENE:
        if b in veze_kolo.get(a, []):
            veze_kolo[a].remove(b)
        if a in veze_kolo.get(b, []):
            veze_kolo[b].remove(a)
    grane = grane_od_veza(veze_kolo, kubiti_svi)
    aktivni = grane[0] + grane[1]
    aktivni_skup = set(aktivni)
    print("SEGMENT POCETAK kubita", len(aktivni),
          "grane", [len(g) for g in grane],
          "korijeni", KORIJENI, "grlo", iste)

    def veze_za(ostali):
        ostali_skup = set(ostali)
        veze_f = {v: [u for u in veze_kolo.get(v, [])
                      if u in ostali_skup] for v in ostali}
        for a, b in iste:
            if a in ostali_skup and b in ostali_skup:
                if b not in veze_f.get(a, []):
                    veze_f.setdefault(a, []).append(b)
                if a not in veze_f.get(b, []):
                    veze_f.setdefault(b, []).append(a)
        return veze_f

    def pritisak_tijela(ostali):
        veze_f = veze_za(ostali)
        pritisak = {}
        for v in ostali:
            cz_zbir = sum(
                cz_mapa.get(tuple(sorted((v, u))), 0.0)
                for u in veze_f.get(v, []))
            pritisak[v] = readout.get(v, 0.0) + cz_zbir / 2.0
        dubina = {}
        red = deque()
        for k in KORIJENI:
            if k in ostali:
                dubina[k] = 0
                red.append(k)
        while red:
            v = red.popleft()
            for u in veze_f.get(v, []):
                if u not in dubina:
                    dubina[u] = dubina[v] + 1
                    red.append(u)
        otkucaji = {}
        for v in ostali:
            d = dubina.get(v, -1)
            otkucaji.setdefault(d, []).append(v)
        otkucaj_zapis = []
        for d in sorted(otkucaji):
            clanovi = otkucaji[d]
            otkucaj_zapis.append({
                "otkucaj": d,
                "kubita": len(clanovi),
                "pritisak": round(sum(pritisak[v]
                                      for v in clanovi), 6),
                "najveci": sorted(
                    clanovi, key=lambda v: pritisak[v],
                    reverse=True)[:3]})
        ukupno = sum(pritisak.values())
        najtezi = max(otkucaj_zapis,
                      key=lambda x: x["pritisak"]) \
            if otkucaj_zapis else None
        return {
            "pritisak": pritisak,
            "ukupno": ukupno,
            "zivost": math.exp(-ukupno),
            "otkucaji": otkucaj_zapis,
            "najtezi_otkucaj": najtezi,
            "dubina_max": max(dubina.values())
            if dubina else None}

    prije = pritisak_tijela(aktivni)
    print("SEGMENT FLESH PRIJE pritisak_ukupno",
          round(prije["ukupno"], 6),
          "zivost", round(prije["zivost"], 6),
          "dubina_max", prije["dubina_max"])
    print("SEGMENT NAJTEZI OTKUCAJ", prije["najtezi_otkucaj"])
    for o in prije["otkucaji"]:
        print("SEGMENT OTKUCAJ", o)
    rang = sorted(aktivni,
                  key=lambda v: prije["pritisak"][v],
                  reverse=True)
    for i, v in enumerate(rang[:15]):
        print("SEGMENT PRITISAK RANG", i,
              "kubit", v, "bit", maska[v],
              "grana", "A" if v in grane[0] else "B",
              "pritisak", round(prije["pritisak"][v], 6),
              "readout", readout.get(v),
              "zivost", round(math.exp(
                  -prije["pritisak"][v]), 6),
              "grlo", v in grlo,
              "korijen", v in KORIJENI)
    for grana_ime, grana in [("A", grane[0]), ("B", grane[1])]:
        zbir = sum(prije["pritisak"][v] for v in grana)
        print("SEGMENT GRANA", grana_ime,
              "kubita", len(grana),
              "pritisak", round(zbir, 6),
              "zivost", round(math.exp(-zbir), 6))
    zbir_grlo = sum(prije["pritisak"][v] for v in set(grlo)
                    if v in aktivni_skup)
    print("SEGMENT GRLO pritisak", round(zbir_grlo, 6),
          "kubiti", sorted(set(grlo)))
    kandidati = [[8, 9], [143, 144], [147, 148], [42, 41]]
    simulacije = []
    for par in kandidati:
        ostali = [x for x in aktivni if x not in par]
        poslije = pritisak_tijela(ostali)
        zapis_sim = {
            "par": par,
            "pritisak_skinut": round(
                prije["ukupno"] - poslije["ukupno"], 6),
            "pritisak_poslije": round(poslije["ukupno"], 6),
            "zivost_poslije": round(poslije["zivost"], 6),
            "najtezi_otkucaj": poslije["najtezi_otkucaj"]}
        simulacije.append(zapis_sim)
        print("SEGMENT UKLONI PRITISAK PAR", zapis_sim)
    batch = [8, 9, 143, 144]
    ostali = [x for x in aktivni if x not in batch]
    poslije = pritisak_tijela(ostali)
    zapis_batch = {
        "batch": [[8, 9], [143, 144]],
        "pritisak_skinut": round(
            prije["ukupno"] - poslije["ukupno"], 6),
        "pritisak_poslije": round(poslije["ukupno"], 6),
        "zivost_poslije": round(poslije["zivost"], 6),
        "najtezi_otkucaj": poslije["najtezi_otkucaj"]}
    print("SEGMENT UKLONI PRITISAK BATCH", zapis_batch)
    print("SEGMENT FLESH REANIMACIJA greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "pritisak_prije": prije["ukupno"],
             "zivost_prije": prije["zivost"],
             "otkucaji": prije["otkucaji"],
             "najtezi_otkucaj": prije["najtezi_otkucaj"],
             "pritisak_rang_top15": [
                 {"kubit": v, "bit": maska[v],
                  "pritisak": prije["pritisak"][v],
                  "readout": readout.get(v)}
                 for v in rang[:15]],
             "simulacije_parovi": simulacije,
             "simulacija_batch": zapis_batch,
             "sha256_lanac": {
                 "master41_json":
                     sha256_fajl("plod_14_master41.json"),
                 "grlo_max_traga3_json":
                     sha256_fajl("plod_14_grlo_max_traga3.json")},
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_flesh_reanimacija.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_flesh_reanimacija.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()