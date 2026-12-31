# plod_14_bez111112c.py qp=1
# FULL ROOT PLOD 14 BEZ VEZE 111 112 ISPRAVKA DICT OSTAJE DICT
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
import copy
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze, stablo_grane
from plod_14_puno_barrier import gradi_puno
from plod_14_bez111112 import suma_kola, ZABRANJENA

N = 156

def main():
    print("FULL ROOT PLOD 14 BEZ VEZE 111 112 ISPRAVKA DICT")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 BEZ111112C qp=1")
    pocetak_vrijeme = time.time()
    with open("plod_14_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska_list = plod["maska"]
    iste = plod["iste_veze"]
    with open("plod_14_master2.json", encoding="utf-8") as f:
        master2 = json.load(f)
    master = master2["master2"]
    izbaceni = set(master["izbaceni"])
    print("SEGMENT MASTER izbaceni", master["izbaceni"],
          "kubita", master["kubita"],
          "vaga nula", master["vaga_nula"],
          "jedan", master["vaga_jedan"],
          "grane", master["grane"],
          "jaki", master["jaki"],
          "iste grlo", iste)
    with open("kalibracija_svjeza.json", encoding="utf-8") as f:
        kalibracija = json.load(f)
    cz_mapa = {}
    for kljuc, vrijednost in kalibracija["cz_greska"].items():
        dijelovi = str(kljuc).split("-")
        a = int(dijelovi[0])
        b = int(dijelovi[1])
        cz_mapa[(a, b)] = vrijednost
        cz_mapa[(b, a)] = vrijednost
    print("SEGMENT ZABRANJENA VEZA", ZABRANJENA,
          "greska", cz_mapa.get(ZABRANJENA))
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
    kubiti_svi, veze = napravi_veze(
        edges, iste_skup, izbaceni, cz_mapa)
    print("SEGMENT OBLIK VEZE tip", type(veze).__name__,
          "susjedi 111", veze.get(111),
          "susjedi 112", veze.get(112))
    zapisi = []
    for ime, zabrani in [("SA111112", False),
                         ("BEZ111112", True)]:
        veze_kolo = copy.deepcopy(veze)
        if zabrani:
            if 112 in veze_kolo.get(111, []):
                veze_kolo[111].remove(112)
            if 111 in veze_kolo.get(112, []):
                veze_kolo[112].remove(111)
            edges_kolo = [e for e in edges
                          if tuple(sorted(e)) != ZABRANJENA]
        else:
            edges_kolo = edges
        print("SEGMENT", ime,
              "susjedi 111", veze_kolo.get(111),
              "susjedi 112", veze_kolo.get(112))
        grane = grane_od_veza(veze_kolo, kubiti_svi)
        velicine = [len(g) for g in grane]
        print("SEGMENT", ime,
              "grana broj", len(grane),
              "velicine", velicine)
        if len(grane) != 2:
            zapisi.append({"ime": ime, "grana_broj": len(grane),
                           "velicine": velicine,
                           "cijelo": False})
            print("SEGMENT GRESKA", ime,
                  "stablo nije 2 grane")
            continue
        grane_podaci = []
        for redni in range(len(grane)):
            grana = grane[redni]
            jak, veze_stabla = stablo_grane(
                veze_kolo, cz_mapa, grana, grlo, readout)
            print("SEGMENT", ime, "GRANA", redni,
                  "velicina", len(grana),
                  "jak kubit", jak,
                  "veza stabla", len(veze_stabla))
            grane_podaci.append((jak, veze_stabla, grana))
        kolo = gradi_puno(grane_podaci, iste, maska_list, True)
        aktivni = grane[0] + grane[1]
        mjerenje = suma_kola(kolo, aktivni, edges_kolo,
                             cz_mapa, readout)
        mjerenje["ime"] = ime
        mjerenje["velicine"] = velicine
        mjerenje["cijelo"] = True
        zapisi.append(mjerenje)
        print("SEGMENT KOLO", ime,
              "cz", mjerenje["cz"],
              "dubina", mjerenje["dubina"],
              "suma cz", round(mjerenje["suma_cz_greske"], 6),
              "suma ukupno", round(mjerenje["suma_ukupno"], 6),
              "prezivljavanje",
              round(mjerenje["prezivljavanje_ukupno"], 6),
              "zabranjena u kolu",
              mjerenje["zabranjena_u_kolu"])
        for veza in mjerenje["najgore_cz_veze"]:
            print("SEGMENT NAJGORA CZ", ime,
                  "veza", veza[0], veza[1],
                  "broj", veza[2],
                  "greska", veza[3])
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "master_izbaceni": master["izbaceni"],
             "iste_grlo": iste,
             "zabranjena_veza": list(ZABRANJENA),
             "mjerenja": zapisi,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_bez111112c.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_bez111112c.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()