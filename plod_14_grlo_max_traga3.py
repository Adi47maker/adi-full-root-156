# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_grlo_max_traga3.py NEISKORISTENE VEZE KRUGOVI
import json
import hashlib
import time
import copy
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
    print("PLOD 14 GRLO MAX TRAGA3 NEISKORISTENE VEZE KRUGOVI")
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
    iste_skup = set()
    for a, b in iste:
        iste_za_veze.add((a, b))
        iste_za_veze.add((b, a))
        iste_skup.add(tuple(sorted((a, b))))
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
    koristene = set()
    for a in veze_kolo:
        for b in veze_kolo[a]:
            koristene.add(tuple(sorted((a, b))))
    neiskoristene = []
    vidjene = set()
    for a, b in edges:
        veza = tuple(sorted((a, b)))
        if veza in vidjene:
            continue
        vidjene.add(veza)
        if a not in aktivni_skup or b not in aktivni_skup:
            continue
        if veza in koristene or veza in iste_skup:
            continue
        ga = "A" if a in grane[0] else "B"
        gb = "A" if b in grane[0] else "B"
        neiskoristene.append({
            "veza": [veza[0], veza[1]],
            "grane": ga + gb,
            "bitovi": [maska[a], maska[b]],
            "cz_greska": cz_mapa.get(veza),
            "readout": [readout.get(a), readout.get(b)]})
    neiskoristene.sort(
        key=lambda x: x["cz_greska"]
        if isinstance(x["cz_greska"], (int, float)) else 9.9)
    print("SEGMENT NEISKORISTENE VEZE ukupno",
          len(neiskoristene),
          "AA", len([z for z in neiskoristene
                     if z["grane"] == "AA"]),
          "BB", len([z for z in neiskoristene
                     if z["grane"] == "BB"]),
          "AB", len([z for z in neiskoristene
                     if z["grane"] in ("AB", "BA")]))
    for i, z in enumerate(neiskoristene[:20]):
        print("SEGMENT NEISKORISTENA", i, z)

    def broj_cijelih_parova(dodatne):
        veze2 = copy.deepcopy(veze_kolo)
        for z in dodatne:
            a, b = z["veza"]
            if b not in veze2.get(a, []):
                veze2.setdefault(a, []).append(b)
            if a not in veze2.get(b, []):
                veze2.setdefault(b, []).append(a)
        bit0 = [v for v in aktivni if maska[v] == 0
                and v not in grlo and v not in KORIJENI]
        bit1 = [v for v in aktivni if maska[v] == 1
                and v not in grlo and v not in KORIJENI]
        cijeli = []
        for a in bit0:
            for b in bit1:
                ostali = [x for x in aktivni
                          if x != a and x != b]
                ostali_skup = set(ostali)
                veze_f = {v: [u for u in veze2.get(v, [])
                              if u in ostali_skup]
                          for v in ostali}
                g = grane_od_veza(veze_f, ostali)
                if len(g) == 2 and \
                        len(g[0]) + len(g[1]) == 74:
                    cijeli.append({
                        "par": [a, b],
                        "grane": [len(g[0]), len(g[1])],
                        "readout_zbir": readout.get(a, 0.0)
                        + readout.get(b, 0.0)})
        cijeli.sort(key=lambda x: x["readout_zbir"],
                    reverse=True)
        return cijeli

    simulacije = []
    for broj in [0, 2, 4, 6, 8, 12, 16, 24]:
        dodatne = neiskoristene[:broj]
        cijeli = broj_cijelih_parova(dodatne)
        cz_zbir = round(sum(
            z["cz_greska"] for z in dodatne
            if isinstance(z["cz_greska"], (int, float))), 6)
        zapis_sim = {
            "dodatnih_veza": broj,
            "cz_zbir_dodatnih": cz_zbir,
            "cijelih_parova": len(cijeli),
            "najbolji_par": cijeli[0] if cijeli else None,
            "veze": [z["veza"] for z in dodatne]}
        simulacije.append(zapis_sim)
        print("SEGMENT SIMULACIJA plus", broj,
              "cz_zbir", cz_zbir,
              "cijelih_parova", len(cijeli),
              "najbolji", cijeli[0] if cijeli else None)
    if not neiskoristene:
        greske.append("nema neiskoristenih veza")
    print("SEGMENT GRLO MAX3 greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "grlo_sada": iste,
             "neiskoristene_veze": neiskoristene,
             "simulacije": simulacije,
             "sha256_lanac": {
                 "master41_json":
                     sha256_fajl("plod_14_master41.json"),
                 "grlo_max_traga2_json":
                     sha256_fajl("plod_14_grlo_max_traga2.json")},
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_grlo_max_traga3.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_grlo_max_traga3.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()