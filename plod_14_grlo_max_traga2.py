# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_grlo_max_traga2.py MOST KUBITI I ZABRANJENE VEZE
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
    print("PLOD 14 GRLO MAX TRAGA2 MOST KUBITI ZABRANJENE")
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
    iste_za_veze = set()
    for a, b in iste:
        iste_za_veze.add((a, b))
        iste_za_veze.add((b, a))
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
    zabranjene_zive = []
    for a, b in ZABRANJENE:
        veza = tuple(sorted((a, b)))
        zapis = {
            "veza": [a, b],
            "oba_aktivna": a in aktivni_skup
            and b in aktivni_skup,
            "grane": ("A" if a in grane[0] else "B")
            + ("A" if b in grane[0] else "B")
            if a in aktivni_skup and b in aktivni_skup
            else None,
            "bitovi": [maska[a], maska[b]],
            "cz_greska": cz_mapa.get(veza),
            "readout": [readout.get(a), readout.get(b)]}
        zabranjene_zive.append(zapis)
        print("SEGMENT ZABRANJENA VEZA", zapis)
    mostovi = []
    for v in IZBACENI41:
        sus_a = sorted(u for u in susjedi[v] if u in grane[0])
        sus_b = sorted(u for u in susjedi[v] if u in grane[1])
        if sus_a and sus_b:
            zapis = {
                "kubit": v, "bit": maska[v],
                "susjedi_A": sus_a, "susjedi_B": sus_b,
                "veza_preko": len(sus_a) + len(sus_b),
                "readout": readout.get(v),
                "cz_zbir": round(sum(
                    cz_mapa.get(tuple(sorted((v, u))), 0.0)
                    for u in sus_a + sus_b), 6)}
            mostovi.append(zapis)
            print("SEGMENT MOST KUBIT", zapis)
    mostovi.sort(key=lambda x: (-x["veza_preko"],
                                x["readout"] or 9.9))
    print("SEGMENT MOST KUBITA ukupno", len(mostovi),
          "bit0", len([m for m in mostovi if m["bit"] == 0]),
          "bit1", len([m for m in mostovi if m["bit"] == 1]))
    parovi_povratka = []
    for m0 in [m for m in mostovi if m["bit"] == 0]:
        for m1 in [m for m in mostovi if m["bit"] == 1]:
            parovi_povratka.append({
                "par_povratka": [m0["kubit"], m1["kubit"]],
                "nove_veze_preko": m0["veza_preko"]
                + m1["veza_preko"],
                "readout_zbir": (m0["readout"] or 0)
                + (m1["readout"] or 0),
                "cz_zbir": round(m0["cz_zbir"]
                                 + m1["cz_zbir"], 6)})
    parovi_povratka.sort(
        key=lambda x: (-x["nove_veze_preko"],
                       x["readout_zbir"]))
    print("SEGMENT PAROVI POVRATKA ukupno",
          len(parovi_povratka))
    for i, p in enumerate(parovi_povratka[:10]):
        print("SEGMENT POVRATAK RANG", i, p)
    if not mostovi:
        greske.append("nema most kubita")
    print("SEGMENT GRLO MAX2 greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "grlo_sada": iste,
             "zabranjene_zive": zabranjene_zive,
             "most_kubiti": mostovi,
             "parovi_povratka_top10": parovi_povratka[:10],
             "sha256_lanac": {
                 "master41_json":
                     sha256_fajl("plod_14_master41.json"),
                 "grlo_max_traga_json":
                     sha256_fajl("plod_14_grlo_max_traga.json")},
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_grlo_max_traga2.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_grlo_max_traga2.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()