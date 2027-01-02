# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_sirenje2_traga.py SLJEDECI PAR ZILA ZDRAVLJE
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
    print("PLOD 14 SIRENJE2 TRAGA SLJEDECI PAR ZILA")
    pocetak = time.time()
    greske = []
    with open("plod_14_master44_sirenje.json",
              encoding="utf-8") as f:
        master44 = json.load(f)
    aktivni0 = master44["aktivni"]
    print("SEGMENT VEZA MASTER44 kubita", master44.get("kubita"),
          "grane", master44.get("grane"),
          "vaga", master44.get("vaga_aktivna"),
          "suma", master44.get("suma"),
          "zakljucano", master44.get("zakljucano"))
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
        edges, iste_za_veze, set(IZBACENI44), cz_mapa)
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
    kandidati = []
    for v in IZBACENI44:
        sus_aktivni = sorted(u for u in susjedi[v]
                             if u in aktivni_skup)
        if not sus_aktivni:
            continue
        sus_a = [u for u in sus_aktivni if u in grane0[0]]
        sus_b = [u for u in sus_aktivni if u in grane0[1]]
        udaljenost = min(
            min(dubine[k].get(u, 99) + 1 for u in sus_aktivni)
            for k in KORIJENI)
        najblizi = min(
            KORIJENI,
            key=lambda k: min(dubine[k].get(u, 99)
                              for u in sus_aktivni))
        cz_zbir = sum(
            cz_mapa.get(tuple(sorted((v, u))), 0.0)
            for u in sus_aktivni)
        pritisak = readout.get(v, 0.0) + cz_zbir / 2.0
        kandidati.append({
            "kubit": v, "bit": maska[v],
            "susjedi_A": sus_a, "susjedi_B": sus_b,
            "veza": len(sus_aktivni),
            "preko_grla": bool(sus_a and sus_b),
            "udaljenost_od_korijena": udaljenost,
            "najblizi_korijen": najblizi,
            "pritisak": pritisak,
            "readout": readout.get(v),
            "otrov": (readout.get(v) or 0) > 0.03})
    zdravi = [k for k in kandidati if not k["otrov"]]
    otrovni = [k for k in kandidati if k["otrov"]]
    print("SEGMENT KANDIDATI ukupno", len(kandidati),
          "zdravi", len(zdravi),
          "bit0", len([k for k in zdravi if k["bit"] == 0]),
          "bit1", len([k for k in zdravi if k["bit"] == 1]),
          "otrovni", len(otrovni))
    for k in otrovni:
        print("SEGMENT OTROV IZBJEGNI", k)
    zdravi.sort(key=lambda x: (x["pritisak"],
                               x["udaljenost_od_korijena"],
                               -x["veza"]))
    for i, k in enumerate(zdravi[:15]):
        print("SEGMENT ZILA ZDRAVA RANG", i, k)
    parovi = []
    for k0 in [k for k in zdravi if k["bit"] == 0]:
        for k1 in [k for k in zdravi if k["bit"] == 1]:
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
                "readout_zbir": (k0["readout"] or 0)
                + (k1["readout"] or 0),
                "kubita_poslije": len(aktivni0) + 2,
                "vaga_poslije": [38, 0, 38]})
    parovi.sort(key=lambda x: (x["pritisak_zbir"],
                               sum(x["udaljenosti"]),
                               -x["veza_ukupno"]))
    print("SEGMENT PAROVI SIRENJE2 ukupno", len(parovi))
    for i, p in enumerate(parovi[:10]):
        print("SEGMENT SIRENJE2 RANG", i,
              "par", p["par_povratka"],
              "korijeni", p["korijeni"],
              "udaljenosti", p["udaljenosti"],
              "veza", p["veza_ukupno"],
              "preko_grla", p["preko_grla"],
              "pritisak_zbir", round(p["pritisak_zbir"], 6),
              "readout_zbir", round(p["readout_zbir"], 6),
              "vaga", p["vaga_poslije"])
    if not parovi:
        greske.append("nema zdravog para sirenja2")
    print("SEGMENT SIRENJE2 TRAGA greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "kandidati_zdravi_top15": zdravi[:15],
             "otrovni": otrovni,
             "parovi_sirenje2_top10": parovi[:10],
             "sha256_lanac": {
                 "master44_sirenje_json": sha256_fajl(
                     "plod_14_master44_sirenje.json")},
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_sirenje2_traga.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_sirenje2_traga.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()