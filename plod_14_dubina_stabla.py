# plod_14_dubina_stabla.py qp=1
# FULL ROOT PLOD 14 DUBINA STABLA MASTER3 JAKI PREMA CENTRU
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
from collections import deque
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze, stablo_grane
from plod_14_master3 import IZBACENI

N = 156

def udaljenosti(veze, pocetak, grana_skup):
    dist = {pocetak: 0}
    red = deque([pocetak])
    while red:
        v = red.popleft()
        for susjed in veze.get(v, []):
            if susjed not in grana_skup:
                continue
            if susjed in dist:
                continue
            dist[susjed] = dist[v] + 1
            red.append(susjed)
    return dist

def main():
    print("FULL ROOT PLOD 14 DUBINA STABLA MASTER3")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 DUBINA STABLA qp=1")
    pocetak_vrijeme = time.time()
    with open("plod_14_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska_list = plod["maska"]
    iste = plod["iste_veze"]
    with open("kalibracija_svjeza.json", encoding="utf-8") as f:
        kalibracija = json.load(f)
    cz_mapa = {}
    for kljuc, vrijednost in kalibracija["cz_greska"].items():
        dijelovi = str(kljuc).split("-")
        a = int(dijelovi[0])
        b = int(dijelovi[1])
        cz_mapa[(a, b)] = vrijednost
        cz_mapa[(b, a)] = vrijednost
    readout = {}
    for kljuc, vrijednost in kalibracija["kubiti"].items():
        if isinstance(vrijednost.get("readout"), (int, float)):
            readout[int(kljuc)] = vrijednost["readout"]
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    backend = zapis_graf["backendi"][0]
    edges = []
    for e in backend["edges"]:
        edges.append((e[0], e[1]))
    iste_skup = set()
    grlo = []
    for a, b in iste:
        iste_skup.add((a, b))
        iste_skup.add((b, a))
        grlo.append(a)
        grlo.append(b)
    izbaceni = set(IZBACENI)
    kubiti_svi, veze = napravi_veze(
        edges, iste_skup, izbaceni, cz_mapa)
    grane = grane_od_veza(veze, kubiti_svi)
    print("SEGMENT MASTER3 izbaceni", IZBACENI,
          "grane", [len(g) for g in grane],
          "iste grlo", iste)
    zapisi = []
    for redni in range(2):
        grana = grane[redni]
        grana_skup = set(grana)
        jak, veze_stabla = stablo_grane(
            veze, cz_mapa, grana, grlo, readout)
        kandidati = []
        for v in grana:
            dist = udaljenosti(veze, v, grana_skup)
            if len(dist) != len(grana):
                continue
            kandidati.append({
                "kubit": v,
                "bit": maska_list[v],
                "readout": readout.get(v),
                "najveca_udaljenost": max(dist.values()),
                "suma_udaljenosti": sum(dist.values()),
                "susjeda": len(veze.get(v, []))})
        po_dubini = sorted(
            kandidati,
            key=lambda x: (x["najveca_udaljenost"],
                           x["suma_udaljenosti"]))
        jaki_zapis = None
        for k in kandidati:
            if k["kubit"] == jak:
                jaki_zapis = k
        print("SEGMENT GRANA", redni,
              "velicina", len(grana),
              "jak kubit", jak,
              "bit", maska_list[jak],
              "readout", readout.get(jak),
              "najveca udaljenost",
              jaki_zapis["najveca_udaljenost"],
              "suma udaljenosti",
              jaki_zapis["suma_udaljenosti"],
              "veza stabla", len(veze_stabla))
        for rang in range(min(5, len(po_dubini))):
            k = po_dubini[rang]
            print("SEGMENT CENTAR RANG", redni, rang,
                  "kubit", k["kubit"],
                  "bit", k["bit"],
                  "readout", k["readout"],
                  "najveca udaljenost",
                  k["najveca_udaljenost"],
                  "suma udaljenosti",
                  k["suma_udaljenosti"],
                  "susjeda", k["susjeda"])
        zapisi.append({"grana": redni,
                       "velicina": len(grana),
                       "jak": jaki_zapis,
                       "centar_top5": po_dubini[:5]})
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "master3_izbaceni": IZBACENI,
             "iste_grlo": iste,
             "grane": zapisi,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_dubina_stabla.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_dubina_stabla.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()