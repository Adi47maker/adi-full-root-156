# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_batch_traga2.py FILTRIRANE VEZE SVI PAROVI 0+1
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
    print("PLOD 14 BATCH TRAGA2 FILTRIRANE VEZE SVI PAROVI 0+1")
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
    iste_skup = set()
    for a, b in iste:
        iste_skup.add((a, b))
        iste_skup.add((b, a))
        grlo.append(a)
        grlo.append(b)
    with open("kalibracija_ibm_kingston.json",
              encoding="utf-8") as f:
        kalibracija = json.load(f)
    cz_mapa = {}
    for kljuc, vrijednost in kalibracija["cz_greska"].items():
        a, b = [int(x) for x in str(kljuc).split("-")]
        cz_mapa[(a, b)] = vrijednost
        cz_mapa[(b, a)] = vrijednost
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
        edges, iste_skup, set(IZBACENI41), cz_mapa)
    veze_kolo = copy.deepcopy(veze)
    for a, b in ZABRANJENE:
        if b in veze_kolo.get(a, []):
            veze_kolo[a].remove(b)
        if a in veze_kolo.get(b, []):
            veze_kolo[b].remove(a)

    def grane_za(ostali):
        ostali_skup = set(ostali)
        veze_f = {v: [u for u in veze_kolo.get(v, [])
                      if u in ostali_skup] for v in ostali}
        return grane_od_veza(veze_f, ostali)

    grane0 = grane_za(kubiti_svi)
    aktivni0 = grane0[0] + grane0[1]
    print("SEGMENT POCETAK kubita", len(aktivni0),
          "grane", [len(g) for g in grane0],
          "korijeni", KORIJENI, "grlo", iste)
    if len(aktivni0) != 76:
        greske.append("pocetak nije 76")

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
                if len(g[0]) == 0 or len(g[1]) == 0:
                    odbijeno["prazna"] = \
                        odbijeno.get("prazna", 0) + 1
                    continue
                cijeli.append({
                    "par": [a, b],
                    "grupa": grupa_od(grane, a, b),
                    "grane": [len(g[0]), len(g[1])],
                    "readout_zbir": readout.get(a, 0.0)
                    + readout.get(b, 0.0),
                    "ostali": ostali,
                    "grane_lista": g})
        cijeli.sort(key=lambda x: x["readout_zbir"],
                    reverse=True)
        return cijeli, odbijeno

    parovi1, odbijeno1 = svi_parovi(aktivni0, grane0, 74)
    print("SEGMENT PAR38 SVI cijelih", len(parovi1),
          "odbijeno", odbijeno1)
    for i, p in enumerate(parovi1[:10]):
        print("SEGMENT PAR38 RANG", i,
              "par", p["par"], "grupa", p["grupa"],
              "grane", p["grane"],
              "readout_zbir", round(p["readout_zbir"], 6))
    batchi = []
    for p1 in parovi1:
        parovi2, odbijeno2 = svi_parovi(
            p1["ostali"], p1["grane_lista"], 72)
        print("SEGMENT PAR39 poslije", p1["par"],
              "cijelih", len(parovi2),
              "odbijeno", odbijeno2)
        for p2 in parovi2[:5]:
            batchi.append({
                "parovi": [
                    {"par": p1["par"], "grupa": p1["grupa"],
                     "readout_zbir": p1["readout_zbir"]},
                    {"par": p2["par"], "grupa": p2["grupa"],
                     "readout_zbir": p2["readout_zbir"]}],
                "grupe": [p1["grupa"], p2["grupa"]],
                "grane1": p1["grane"],
                "grane2": p2["grane"],
                "izbaceni1": sorted(IZBACENI41 + p1["par"]),
                "izbaceni2": sorted(IZBACENI41 + p1["par"]
                                    + p2["par"]),
                "readout_zbir": p1["readout_zbir"]
                + p2["readout_zbir"]})
    batchi.sort(key=lambda x: x["readout_zbir"], reverse=True)
    print("SEGMENT BATCH SVI cijelih", len(batchi))
    for i, b in enumerate(batchi[:10]):
        print("SEGMENT BATCH RANG", i,
              "parovi", [p["par"] for p in b["parovi"]],
              "grupe", b["grupe"],
              "grane1", b["grane1"], "grane2", b["grane2"],
              "readout_zbir", round(b["readout_zbir"], 6))
    if not batchi:
        greske.append("nema batcha ni bez sigurni filtera")
    print("SEGMENT TRAGA2 greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "par38_cijelih": len(parovi1),
             "par38_top10": [
                 {"par": p["par"], "grupa": p["grupa"],
                  "grane": p["grane"],
                  "readout_zbir": p["readout_zbir"]}
                 for p in parovi1[:10]],
             "batch_cijelih": len(batchi),
             "batch_top10": batchi[:10],
             "sha256_lanac": {
                 "master41_json":
                     sha256_fajl("plod_14_master41.json")},
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_batch_traga2.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_batch_traga2.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()