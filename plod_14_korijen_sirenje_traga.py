# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_korijen_sirenje_traga.py PRIHRANI KORIJEN SIRENJE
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
    print("PLOD 14 KORIJEN SIRENJE PRIHRANI KORIJEN")
    pocetak = time.time()
    greske = []
    with open("plod_14_master42.json", encoding="utf-8") as f:
        master42 = json.load(f)
    aktivni0 = master42["aktivni"]
    hrana42 = {}
    with open("plod_14_flesh_hrana2.json", encoding="utf-8") as f:
        hrana_zapis = json.load(f)
    for h in hrana_zapis["hrana"]:
        hrana42[h["kubit"]] = h
    print("SEGMENT VEZA MASTER42 kubita", master42.get("kubita"),
          "grane", master42.get("grane"),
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
    pritisak = {}
    for v in aktivni0:
        cz_zbir = sum(
            cz_mapa.get(tuple(sorted((v, u))), 0.0)
            for u in veze_pune.get(v, []))
        pritisak[v] = readout.get(v, 0.0) + cz_zbir / 2.0

    def dubina_od(korijen):
        dubina = {korijen: 0}
        red = deque([korijen])
        while red:
            v = red.popleft()
            for u in veze_pune.get(v, []):
                if u not in dubina:
                    dubina[u] = dubina[v] + 1
                    red.append(u)
        return dubina

    dubine = {k: dubina_od(k) for k in KORIJENI}
    for k in KORIJENI:
        grana = "A" if k in grane0[0] else "B"
        print("SEGMENT KORIJEN", k, "bit", maska[k],
              "grana", grana,
              "pritisak", round(pritisak[k], 6),
              "readout", readout.get(k),
              "hrana_udio",
              round(hrana42[k]["udio_hrane"], 6)
              if k in hrana42 else None,
              "kut_hrane",
              round(hrana42[k]["kut_hrane"], 6)
              if k in hrana42 else None,
              "susjedi_aktivni",
              sorted(u for u in susjedi[k]
                     if u in aktivni_skup),
              "susjedi_uklonjeni",
              sorted(u for u in susjedi[k]
                     if u in IZBACENI42))
        for d in range(0, 5):
            sloj = [v for v in aktivni0
                    if dubine[k].get(v, -1) == d]
            if sloj:
                print("SEGMENT KORIJEN", k, "OTKUCAJ", d,
                      "kubita", len(sloj), "kubiti", sloj,
                      "pritisak", round(sum(
                          pritisak[v] for v in sloj), 6),
                      "hrana_udio", round(sum(
                          hrana42[v]["udio_hrane"]
                          for v in sloj if v in hrana42), 6))
    zbir_grlo = sum(pritisak[v] for v in set(grlo))
    print("SEGMENT GRLO pritisak", round(zbir_grlo, 6),
          "kubiti", sorted(set(grlo)),
          "udaljenost_od_korijena",
          {str(k): {str(v): dubine[k].get(v)
                    for v in sorted(set(grlo))}
           for k in KORIJENI})
    kandidati = []
    for v in IZBACENI42:
        sus_aktivni = sorted(u for u in susjedi[v]
                             if u in aktivni_skup)
        if not sus_aktivni:
            continue
        sus_a = [u for u in sus_aktivni if u in grane0[0]]
        sus_b = [u for u in sus_aktivni if u in grane0[1]]
        udaljenost = min(
            min(dubine[k].get(u, 99) + 1 for u in sus_aktivni)
            for k in KORIJENI)
        najblizi_korijen = min(
            KORIJENI,
            key=lambda k: min(dubine[k].get(u, 99)
                              for u in sus_aktivni))
        cz_zbir = sum(
            cz_mapa.get(tuple(sorted((v, u))), 0.0)
            for u in sus_aktivni)
        zapis_v = {
            "kubit": v, "bit": maska[v],
            "susjedi_A": sus_a, "susjedi_B": sus_b,
            "veza": len(sus_aktivni),
            "preko_grla": bool(sus_a and sus_b),
            "udaljenost_od_korijena": udaljenost,
            "najblizi_korijen": najblizi_korijen,
            "pritisak": readout.get(v, 0.0) + cz_zbir / 2.0,
            "readout": readout.get(v)}
        kandidati.append(zapis_v)
    blizu = [k for k in kandidati
             if k["udaljenost_od_korijena"] <= 4]
    blizu.sort(key=lambda x: (x["udaljenost_od_korijena"],
                              -x["veza"], x["pritisak"]))
    print("SEGMENT ZILE OKO KORIJENA ukupno", len(blizu),
          "bit0", len([k for k in blizu if k["bit"] == 0]),
          "bit1", len([k for k in blizu if k["bit"] == 1]))
    for i, k in enumerate(blizu[:20]):
        print("SEGMENT ZILA RANG", i, k)
    parovi = []
    for k0 in [k for k in blizu if k["bit"] == 0]:
        for k1 in [k for k in blizu if k["bit"] == 1]:
            parovi.append({
                "par_povratka": [k0["kubit"], k1["kubit"]],
                "korijeni": [k0["najblizi_korijen"],
                             k1["najblizi_korijen"]],
                "udaljenosti": [
                    k0["udaljenost_od_korijena"],
                    k1["udaljenost_od_korijena"]],
                "veza_ukupno": k0["veza"] + k1["veza"],
                "preko_grla": int(k0["preko_grla"])
                + int(k1["preko_grla"]),
                "pritisak_zbir": k0["pritisak"]
                + k1["pritisak"],
                "kubita_poslije": len(aktivni0) + 2,
                "vaga_poslije": [37, 0, 37]})
    parovi.sort(key=lambda x: (sum(x["udaljenosti"]),
                               -x["veza_ukupno"],
                               x["pritisak_zbir"]))
    print("SEGMENT PAROVI KORIJEN SIRENJE ukupno", len(parovi))
    for i, p in enumerate(parovi[:10]):
        print("SEGMENT KORIJEN SIRENJE RANG", i,
              "par", p["par_povratka"],
              "korijeni", p["korijeni"],
              "udaljenosti", p["udaljenosti"],
              "veza", p["veza_ukupno"],
              "preko_grla", p["preko_grla"],
              "pritisak_zbir", round(p["pritisak_zbir"], 6),
              "vaga", p["vaga_poslije"])
    if not parovi:
        greske.append("nema para oko korijena")
    print("SEGMENT KORIJEN SIRENJE greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "korijeni": KORIJENI,
             "grlo": iste,
             "grlo_pritisak": zbir_grlo,
             "zile_oko_korijena": blizu[:20],
             "parovi_korijen_sirenje_top10": parovi[:10],
             "sha256_lanac": {
                 "master42_json":
                     sha256_fajl("plod_14_master42.json"),
                 "flesh_hrana2_json":
                     sha256_fajl("plod_14_flesh_hrana2.json")},
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_korijen_sirenje_traga.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_korijen_sirenje_traga.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()