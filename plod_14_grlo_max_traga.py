# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_grlo_max_traga.py PROSIRI GRLO NA MAXIMUM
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
    print("PLOD 14 GRLO MAX TRAGA PROSIRI GRLO NA MAXIMUM")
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
    iste_skup = set()
    for a, b in iste:
        iste_skup.add(tuple(sorted((a, b))))
    zabranjene_skup = set(tuple(sorted(z)) for z in ZABRANJENE)
    print("SEGMENT GRLO SADA iste veze", iste,
          "broj", len(iste))
    print("SEGMENT ZABRANJENE", [list(z) for z in ZABRANJENE])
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
    iste_za_veze = set()
    for a, b in iste:
        iste_za_veze.add((a, b))
        iste_za_veze.add((b, a))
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
          "korijeni", KORIJENI)
    preko = []
    vidjene = set()
    for a, b in edges:
        veza = tuple(sorted((a, b)))
        if veza in vidjene:
            continue
        vidjene.add(veza)
        if a not in aktivni_skup or b not in aktivni_skup:
            continue
        ga = "A" if a in grane[0] else "B"
        gb = "A" if b in grane[0] else "B"
        if ga == gb:
            continue
        zapis = {
            "veza": [veza[0], veza[1]],
            "grane": ga + gb,
            "bitovi": [maska[a], maska[b]],
            "cz_greska": cz_mapa.get(veza),
            "readout": [readout.get(a), readout.get(b)],
            "iste_sada": veza in iste_skup,
            "zabranjena": veza in zabranjene_skup}
        preko.append(zapis)
    preko.sort(key=lambda x: x["cz_greska"]
               if isinstance(x["cz_greska"], (int, float))
               else 9.9)
    print("SEGMENT GRLO MAXIMUM veza preko A-B ukupno",
          len(preko))
    for i, z in enumerate(preko):
        print("SEGMENT GRLO VEZA", i, z)
    nove = [z for z in preko if not z["iste_sada"]]
    print("SEGMENT GRLO NOVE kandidata", len(nove))
    for broj in [2, 4, 6, 8, 12, 16]:
        izbor = nove[:broj]
        if izbor:
            print("SEGMENT GRLO PROSIRENJE plus", broj,
                  "ukupno grlo", len(iste) + len(izbor),
                  "cz zbir novih",
                  round(sum(z["cz_greska"] for z in izbor
                            if isinstance(z["cz_greska"],
                                          (int, float))), 6),
                  "veze", [z["veza"] for z in izbor])
    if not nove:
        greske.append("nema novih veza preko grla")
    print("SEGMENT GRLO MAX greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "grlo_sada": iste,
             "zabranjene": [list(z) for z in ZABRANJENE],
             "veze_preko_AB": preko,
             "nove_kandidata": len(nove),
             "sha256_lanac": {
                 "master41_json":
                     sha256_fajl("plod_14_master41.json"),
                 "batch_traga2_json":
                     sha256_fajl("plod_14_batch_traga2.json")},
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_grlo_max_traga.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_grlo_max_traga.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()