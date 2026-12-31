# plod_14_master2.py qp=1
# FULL ROOT PLOD 14 MASTER2 VISE POCETAKA DVOSTRUKE ZAMJENE
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import itertools
import math
import time
from plod_14_master import mjeri, ispisi

N = 156

def lokalna_zamjena(edges, iste, maska_list, cz_mapa,
                    readout, bazen, pocetni_zapis):
    najbolji = pocetni_zapis
    preskocene = 0
    krug = 0
    while True:
        krug = krug + 1
        poboljsanje = None
        for van in sorted(najbolji["izbaceni"]):
            for unutra in bazen:
                if unutra in najbolji["izbaceni"]:
                    continue
                if maska_list[unutra] != maska_list[van]:
                    continue
                proba_skup = set(najbolji["izbaceni"])
                proba_skup.remove(van)
                proba_skup.add(unutra)
                proba = mjeri(edges, iste, maska_list,
                              cz_mapa, readout, proba_skup)
                if proba is None:
                    preskocene = preskocene + 1
                    continue
                if proba["zbir"] < najbolji["zbir"] - 1e-12:
                    if (poboljsanje is None or
                            proba["zbir"] < poboljsanje["zbir"]):
                        poboljsanje = proba
        if poboljsanje is None:
            break
        najbolji = poboljsanje
        if krug >= 30:
            break
    return najbolji, preskocene

def main():
    print("FULL ROOT PLOD 14 MASTER2 VISE POCETAKA DVOSTRUKE ZAMJENE")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 MASTER2 qp=1")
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
    with open("plod_14_master.json", encoding="utf-8") as f:
        master_zapis = json.load(f)
    bazen = master_zapis["bazen"]
    master = master_zapis["master"]
    ispisi("MASTER STARI", master)
    bazen20 = bazen[:20]
    print("SEGMENT BAZEN20", bazen20)
    pocetni_skupovi = []
    for kombinacija in itertools.combinations(bazen20, 4):
        if 146 not in kombinacija:
            continue
        nula = 0
        jedan = 0
        for v in kombinacija:
            if maska_list[v] == 0:
                nula = nula + 1
            else:
                jedan = jedan + 1
        if nula == 2 and jedan == 2:
            pocetni_skupovi.append(set(kombinacija))
    print("SEGMENT POCETNI SKUPOVI ukupno",
          len(pocetni_skupovi))
    izmjereni = []
    preskocene = 0
    for skup in pocetni_skupovi:
        zapis = mjeri(edges, iste, maska_list,
                      cz_mapa, readout, skup)
        if zapis is None:
            preskocene = preskocene + 1
            continue
        izmjereni.append(zapis)
    izmjereni.sort(key=lambda z: z["zbir"])
    print("SEGMENT IZMJERENI ukupno", len(izmjereni),
          "preskocene", preskocene)
    for i in range(min(10, len(izmjereni))):
        ispisi("POCETNI TOP " + str(i + 1), izmjereni[i])
    najbolji = master
    ukupno_preskocene = preskocene
    vidjeni = set()
    for i in range(min(10, len(izmjereni))):
        kljuc = tuple(izmjereni[i]["izbaceni"])
        if kljuc in vidjeni:
            continue
        vidjeni.add(kljuc)
        lokalni, presk = lokalna_zamjena(
            edges, iste, maska_list, cz_mapa,
            readout, bazen, izmjereni[i])
        ukupno_preskocene = ukupno_preskocene + presk
        ispisi("LOKALNI OD TOP " + str(i + 1), lokalni)
        if lokalni["zbir"] < najbolji["zbir"] - 1e-12:
            najbolji = lokalni
    ispisi("NAJBOLJI PRIJE DVOSTRUKE", najbolji)
    dvostruka_poboljsanje = None
    bazen30 = bazen[:30]
    for van_par in itertools.combinations(
            sorted(najbolji["izbaceni"]), 2):
        for unutra_par in itertools.combinations(bazen30, 2):
            if unutra_par[0] in najbolji["izbaceni"]:
                continue
            if unutra_par[1] in najbolji["izbaceni"]:
                continue
            bitovi_van = sorted([maska_list[van_par[0]],
                                 maska_list[van_par[1]]])
            bitovi_unutra = sorted([maska_list[unutra_par[0]],
                                    maska_list[unutra_par[1]]])
            if bitovi_van != bitovi_unutra:
                continue
            proba_skup = set(najbolji["izbaceni"])
            proba_skup.remove(van_par[0])
            proba_skup.remove(van_par[1])
            proba_skup.add(unutra_par[0])
            proba_skup.add(unutra_par[1])
            proba = mjeri(edges, iste, maska_list,
                          cz_mapa, readout, proba_skup)
            if proba is None:
                ukupno_preskocene = ukupno_preskocene + 1
                continue
            if proba["zbir"] < najbolji["zbir"] - 1e-12:
                if (dvostruka_poboljsanje is None or
                        proba["zbir"]
                        < dvostruka_poboljsanje["zbir"]):
                    dvostruka_poboljsanje = proba
    if dvostruka_poboljsanje is not None:
        najbolji, presk = lokalna_zamjena(
            edges, iste, maska_list, cz_mapa,
            readout, bazen, dvostruka_poboljsanje)
        ukupno_preskocene = ukupno_preskocene + presk
        ispisi("DVOSTRUKA NASLA BOLJE", najbolji)
    else:
        print("SEGMENT DVOSTRUKA nema bolje od najboljeg")
    ispisi("MASTER2 NAJBOLJI", najbolji)
    print("SEGMENT RAZLIKA zbir master2 minus master stari",
          najbolji["zbir"] - master["zbir"],
          "preskocene probe ukupno", ukupno_preskocene)
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "bazen20": bazen20,
             "pocetni_skupovi_ukupno": len(pocetni_skupovi),
             "izmjereni_ukupno": len(izmjereni),
             "top10_pocetni": izmjereni[:10],
             "master_stari": master,
             "master2": najbolji,
             "preskocene_probe": ukupno_preskocene,
             "pravilo": "svaka greska ispravlja promatra razradjuje nadogradjuje",
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_master2.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_master2.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()