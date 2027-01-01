# FULL ROOT QVANTUM 0101/1010
# 156 qubits ibm_kingston + ibm_fez BFS
# seed 418 | vaga 78|0|78
# Heron r2 | Python | Qiskit | SHA-256
# qp = 1
# plod_14_uzroci36.py UZROCI BOLESTI I BOLA
import json
import hashlib
import copy
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze
from plod_14_tezinsko_stablo import KORIJENI
from plod_14_master4 import ZABRANJENE
from plod_14_master36 import IZBACENI36
from plod_14_readout_par import ocijeni

SEED = 418
OSNOVA_DODATNI = [131, 116, 48, 100, 12, 11, 72, 106, 32, 119, 58, 86, 101, 102, 145, 130, 24, 114, 0, 138, 115, 1, 2, 99, 18, 31, 133, 132, 6, 5, 87, 97, 30, 80, 85, 71, 70, 60, 4, 108, 16, 3, 22, 23, 135, 134, 155, 139, 14, 13, 153, 154, 20, 84, 36, 21, 95, 94, 19, 15, 34, 35, 39, 33]

def sha256_fajl(ime):
    try:
        with open(ime, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except FileNotFoundError:
        return None

def main():
    print("FULL ROOT QVANTUM 0101/1010")
    print("156 qubits ibm_kingston + ibm_fez BFS")
    print("seed 418 | vaga 78|0|78")
    print("Heron r2 | Python | Qiskit | SHA-256")
    print("qp = 1")
    print("PLOD 14 UZROCI36 BOLEST BOL LIJECENJE")
    with open("plod_14_master36.json", encoding="utf-8") as f:
        master = json.load(f)
    with open("plod_14_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska = plod["maska"]
    iste = plod["iste_veze"]
    with open("kalibracija_ibm_kingston.json",
              encoding="utf-8") as f:
        kalibracija = json.load(f)
    print("SEGMENT KALIBRACIJA vrijeme",
          kalibracija.get("kalibracija_vrijeme"))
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
        graf = json.load(f)
    edges = None
    for backend in graf["backendi"]:
        ime = backend.get("ime") or backend.get("cip") or ""
        if "kingston" in str(ime):
            edges = [(e[0], e[1]) for e in backend["edges"]]
    if edges is None:
        edges = [(e[0], e[1])
                 for e in graf["backendi"][0]["edges"]]
    iste_skup = set()
    grlo = []
    for a, b in iste:
        iste_skup.add((a, b))
        iste_skup.add((b, a))
        grlo.append(a)
        grlo.append(b)
    kubiti_svi, veze = napravi_veze(
        edges, iste_skup, set(IZBACENI36), cz_mapa)
    veze_kolo = copy.deepcopy(veze)
    for a, b in ZABRANJENE:
        if b in veze_kolo.get(a, []):
            veze_kolo[a].remove(b)
        if a in veze_kolo.get(b, []):
            veze_kolo[b].remove(a)
    grane = grane_od_veza(veze_kolo, kubiti_svi)
    aktivni = grane[0] + grane[1]
    for redni, ime in enumerate(["A", "B"]):
        grana = grane[redni]
        koza = sum(readout.get(v, 0.0) for v in grana)
        slabi = sorted(grana,
                       key=lambda v: readout.get(v, 0.0),
                       reverse=True)[:8]
        print("SEGMENT UZROK GRANA", ime,
              "kubita", len(grana),
              "korijen", KORIJENI[redni],
              "koza readout suma", round(koza, 6),
              "koza po kubitu", round(koza / len(grana), 6),
              "najslabiji", [(v, maska[v],
                               round(readout.get(v, 0.0), 6))
                              for v in slabi])
    koza_ukupno = sum(readout.get(v, 0.0) for v in aktivni)
    top = sorted(aktivni,
                 key=lambda v: readout.get(v, 0.0),
                 reverse=True)
    for broj in [1, 3, 5, 10]:
        dio = sum(readout.get(v, 0.0) for v in top[:broj])
        print("SEGMENT UZROK KOZA top", broj,
              "kubita nose postotak bola",
              round(100.0 * dio / koza_ukupno, 2),
              "kubiti", top[:broj])
    print("SEGMENT UZROK GRLO",
          [(v, maska[v], round(readout.get(v, 0.0), 6))
           for v in grlo],
          "koza grla",
          round(sum(readout.get(v, 0.0) for v in grlo), 6))
    print("SEGMENT UZROK KORIJENI",
          [(v, maska[v], round(readout.get(v, 0.0), 6))
           for v in KORIJENI])
    kola = {k["kolo"]: k for k in master["kola"]}
    for ime in ["A", "B", "PUNO"]:
        k = kola[ime]
        print("SEGMENT UZROK KOLO", ime,
              "dubina", k["dubina"], "cz", k["cz"],
              "suma cz", round(k["suma_cz"], 6),
              "suma readout", round(k["suma_readout"], 6),
              "najgore cz veze", k["najgore_cz_veze"])
    sigurni = {0: [], 1: []}
    for v in aktivni:
        if v in grlo or v in KORIJENI:
            continue
        ostali = [x for x in aktivni if x != v]
        if len(grane_od_veza(veze_kolo, ostali)) == 2:
            sigurni[maska[v]].append(v)
    grupe = {"AA": [], "AB": [], "BA": [], "BB": []}
    for a in sigurni[0]:
        for b in sigurni[1]:
            r = ocijeni(OSNOVA_DODATNI + [a, b], edges,
                        iste_skup, iste, maska,
                        cz_mapa, readout)
            if r is None:
                continue
            ga = "A" if a in grane[0] else "B"
            gb = "A" if b in grane[0] else "B"
            r["novi_par"] = [a, b]
            grupe[ga + gb].append(r)
    najbolji = {}
    for ime, lista in grupe.items():
        lista = sorted(lista, key=lambda x: x["suma_ukupno"])
        print("SEGMENT LIJEK GRUPA", ime,
              "cijelih parova", len(lista))
        for r in lista[:3]:
            print("SEGMENT LIJEK", ime,
                  "par", r["novi_par"],
                  "velicine", r["velicine"],
                  "dubina", r["dubina"],
                  "suma ukupno", round(r["suma_ukupno"], 6),
                  "prezivljavanje",
                  round(r["prezivljavanje"], 6))
        if lista:
            najbolji[ime] = {
                "par": lista[0]["novi_par"],
                "velicine": lista[0]["velicine"],
                "dubina": lista[0]["dubina"],
                "suma_ukupno": lista[0]["suma_ukupno"],
                "prezivljavanje": lista[0]["prezivljavanje"]}
    uzroci = [
        "koza readout je glavni bol",
        "A grana veca i dublja od B",
        "najmanja suma bira B rez jer je jeftiniji",
        "grlo i korijeni se ne smiju rezati",
        "dubina pada tek kad A padne",
        "kalibracija stari, svjeza na dan slanja",
    ]
    for red in uzroci:
        print("SEGMENT UZROK", red)
    zapis = {"qp": 1, "seed": SEED,
             "najbolji_po_grupi": najbolji,
             "uzroci": uzroci,
             "sha256_lanac": {
                 "master36_json":
                     sha256_fajl("plod_14_master36.json")}}
    tekst = json.dumps(zapis, ensure_ascii=False,
                       sort_keys=True)
    zapis["sha256"] = hashlib.sha256(
        tekst.encode("utf-8")).hexdigest()
    with open("plod_14_uzroci36.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_uzroci36.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()