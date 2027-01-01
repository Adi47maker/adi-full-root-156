# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_roditelji_djeca.py PORODICNO STABLO TIJELA
import json
import hashlib
import time
import copy
from collections import deque
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze
from plod_14_tezinsko_stablo import KORIJENI
from plod_14_master4 import ZABRANJENE
from plod_14_master44_sirenje import IZBACENI44, POVRATAK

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
    print("PLOD 14 RODITELJI DJECA PORODICNO STABLO")
    pocetak = time.time()
    greske = []
    with open("plod_14_master44_sirenje.json",
              encoding="utf-8") as f:
        master44 = json.load(f)
    aktivni0 = master44["aktivni"]
    hrana = {h["kubit"]: h for h in master44["hrana"]}
    print("SEGMENT VEZA MASTER44 kubita", master44.get("kubita"),
          "grane", master44.get("grane"),
          "vaga", master44.get("vaga_aktivna"))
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
        edges, iste_za_veze, set(IZBACENI44), cz_mapa)
    veze_kolo = copy.deepcopy(veze)
    for a, b in ZABRANJENE:
        if b in veze_kolo.get(a, []):
            veze_kolo[a].remove(b)
        if a in veze_kolo.get(b, []):
            veze_kolo[b].remove(a)
    grane0 = grane_od_veza(veze_kolo, kubiti_svi)
    print("SEGMENT POCETAK kubita", len(aktivni0),
          "grane", [len(g) for g in grane0],
          "korijeni roditelji", KORIJENI, "grlo", iste)
    veze_pune = copy.deepcopy(veze_kolo)
    for a, b in iste:
        if b not in veze_pune.get(a, []):
            veze_pune.setdefault(a, []).append(b)
        if a not in veze_pune.get(b, []):
            veze_pune.setdefault(b, []).append(a)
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
    djeca = {v: [] for v in aktivni0}
    for v in aktivni0:
        if roditelj.get(v) is not None:
            djeca[roditelj[v]].append(v)
    for k in KORIJENI:
        clanovi = [v for v in aktivni0 if porodica[v] == k]
        print("SEGMENT PORODICA korijen", k,
              "clanova", len(clanovi),
              "djeca_korijena", djeca[k],
              "generacija_max",
              max(generacija[v] for v in clanovi))
    generacije = {}
    for v in aktivni0:
        generacije.setdefault(generacija[v], []).append(v)
    for d in sorted(generacije):
        clanovi = sorted(generacije[d])
        print("SEGMENT GENERACIJA", d,
              "kubita", len(clanovi), "kubiti", clanovi,
              "hrana_udio", round(sum(
                  hrana[v]["udio_hrane"] for v in clanovi
                  if v in hrana), 6))
    rang_roditelji = sorted(
        aktivni0, key=lambda v: len(djeca[v]), reverse=True)
    for i, v in enumerate(rang_roditelji[:12]):
        print("SEGMENT RODITELJ RANG", i, "kubit", v,
              "bit", maska[v],
              "grana", "A" if v in grane0[0] else "B",
              "generacija", generacija[v],
              "porodica", porodica[v],
              "djece", len(djeca[v]), "djeca", djeca[v],
              "roditelj", roditelj[v])
    listovi = [v for v in aktivni0 if not djeca[v]]
    print("SEGMENT LISTOVI djeca bez djece", len(listovi),
          sorted(listovi))
    for v in POVRATAK:
        loza = []
        x = v
        while x is not None:
            loza.append(x)
            x = roditelj.get(x)
        print("SEGMENT NOVA ZILA DIJETE kubit", v,
              "bit", maska[v],
              "roditelj", roditelj.get(v),
              "generacija", generacija.get(v),
              "porodica", porodica.get(v),
              "loza_do_korijena", loza,
              "djeca", djeca.get(v, []))
    for a, b in iste:
        print("SEGMENT GRLO PORODICE veza", [a, b],
              "porodice", [porodica.get(a), porodica.get(b)],
              "generacije", [generacija.get(a),
                              generacija.get(b)],
              "roditelji", [roditelj.get(a), roditelj.get(b)])
    bez_roditelja = [v for v in aktivni0
                     if v not in KORIJENI
                     and roditelj.get(v) is None]
    print("SEGMENT BEZ RODITELJA", bez_roditelja)
    if bez_roditelja:
        greske.append("ima djece bez roditelja")
    if len(generacija) != len(aktivni0):
        greske.append("nisu svi u stablu")
    print("SEGMENT RODITELJI DJECA greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "korijeni": KORIJENI,
             "roditelj": {str(k): v
                          for k, v in roditelj.items()},
             "djeca": {str(k): v for k, v in djeca.items()},
             "generacija": {str(k): v
                            for k, v in generacija.items()},
             "porodica": {str(k): v
                          for k, v in porodica.items()},
             "listovi": sorted(listovi),
             "sha256_lanac": {
                 "master44_sirenje_json": sha256_fajl(
                     "plod_14_master44_sirenje.json")},
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_roditelji_djeca.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_roditelji_djeca.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()