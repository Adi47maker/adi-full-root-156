# plod_14_bez112.py qp=1
# FULL ROOT PLOD 14 BEZ112 MJERENJE VAGA GRANE SUMA PREMA SA112
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze, stablo_grane
from plod_14_puno_barrier import gradi_puno
from plod_14_bez111112 import suma_kola

N = 156

def main():
    print("FULL ROOT PLOD 14 BEZ112 MJERENJE VAGA SUMA")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 BEZ112 qp=1")
    pocetak_vrijeme = time.time()
    with open("plod_14_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska_list = plod["maska"]
    iste = plod["iste_veze"]
    with open("plod_14_master2.json", encoding="utf-8") as f:
        master2 = json.load(f)
    master = master2["master2"]
    print("SEGMENT MASTER izbaceni", master["izbaceni"],
          "kubita", master["kubita"],
          "vaga nula", master["vaga_nula"],
          "jedan", master["vaga_jedan"],
          "grane", master["grane"],
          "jaki", master["jaki"],
          "iste grlo", iste,
          "bit 112", maska_list[112])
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
    print("SEGMENT KUBIT 112 bit", maska_list[112],
          "readout", readout.get(112),
          "cz 111 112", cz_mapa.get((111, 112)))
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
    zapisi = []
    for ime, dodatni in [("SA112", []), ("BEZ112", [112])]:
        izbaceni = set(master["izbaceni"]) | set(dodatni)
        kubiti_svi, veze = napravi_veze(
            edges, iste_skup, izbaceni, cz_mapa)
        grane = grane_od_veza(veze, kubiti_svi)
        velicine = [len(g) for g in grane]
        aktivni = []
        for grana in grane:
            aktivni = aktivni + grana
        vaga_nula = 0
        vaga_jedan = 0
        for v in aktivni:
            if maska_list[v] == 1:
                vaga_jedan = vaga_jedan + 1
            else:
                vaga_nula = vaga_nula + 1
        print("SEGMENT", ime,
              "izbaceni", sorted(izbaceni),
              "kubita", len(aktivni),
              "vaga nula", vaga_nula,
              "jedan", vaga_jedan,
              "grana broj", len(grane),
              "velicine", velicine)
        if len(grane) != 2:
            zapisi.append({"ime": ime, "cijelo": False,
                           "velicine": velicine,
                           "vaga_nula": vaga_nula,
                           "vaga_jedan": vaga_jedan})
            continue
        grane_podaci = []
        for redni in range(len(grane)):
            grana = grane[redni]
            jak, veze_stabla = stablo_grane(
                veze, cz_mapa, grana, grlo, readout)
            print("SEGMENT", ime, "GRANA", redni,
                  "velicina", len(grana),
                  "jak kubit", jak,
                  "veza stabla", len(veze_stabla))
            grane_podaci.append((jak, veze_stabla, grana))
        kolo = gradi_puno(grane_podaci, iste, maska_list, True)
        mjerenje = suma_kola(kolo, aktivni, edges,
                             cz_mapa, readout)
        mjerenje["ime"] = ime
        mjerenje["izbaceni"] = sorted(izbaceni)
        mjerenje["kubita"] = len(aktivni)
        mjerenje["vaga_nula"] = vaga_nula
        mjerenje["vaga_jedan"] = vaga_jedan
        mjerenje["velicine"] = velicine
        mjerenje["cijelo"] = True
        zapisi.append(mjerenje)
        print("SEGMENT KOLO", ime,
              "cz", mjerenje["cz"],
              "dubina", mjerenje["dubina"],
              "suma cz", round(mjerenje["suma_cz_greske"], 6),
              "suma readout",
              round(mjerenje["suma_readout_greske"], 6),
              "suma ukupno", round(mjerenje["suma_ukupno"], 6),
              "prezivljavanje",
              round(mjerenje["prezivljavanje_ukupno"], 6))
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
             "bit_112": maska_list[112],
             "mjerenja": zapisi,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_bez112.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_bez112.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()