# plod_14_vaga7575.py qp=1
# FULL ROOT PLOD 14 VAGA7575 BEZ112 PLUS BIT0 NAJBOLJA SUMA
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
    print("FULL ROOT PLOD 14 VAGA7575 BEZ112 PLUS BIT0")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 VAGA7575 qp=1")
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
    osnova = set(master["izbaceni"]) | {112}
    kandidati = []
    for v in range(N):
        if v in osnova:
            continue
        if maska_list[v] != 0:
            continue
        if v in grlo:
            continue
        if v in master["jaki"]:
            continue
        kandidati.append(v)
    print("SEGMENT KANDIDATA BIT0", len(kandidati), kandidati)
    rezultati = []
    for v in kandidati:
        izbaceni = osnova | {v}
        kubiti_svi, veze = napravi_veze(
            edges, iste_skup, izbaceni, cz_mapa)
        grane = grane_od_veza(veze, kubiti_svi)
        velicine = [len(g) for g in grane]
        if len(grane) != 2:
            continue
        aktivni = grane[0] + grane[1]
        vaga_nula = sum(1 for x in aktivni
                        if maska_list[x] == 0)
        vaga_jedan = sum(1 for x in aktivni
                         if maska_list[x] == 1)
        if vaga_nula != 75 or vaga_jedan != 75:
            continue
        grane_podaci = []
        suma_cz = 0.0
        for redni in range(2):
            jak, veze_stabla = stablo_grane(
                veze, cz_mapa, grane[redni], grlo, readout)
            for a, b in veze_stabla:
                suma_cz = suma_cz + cz_mapa.get((a, b), 0.0)
            grane_podaci.append((jak, veze_stabla, grane[redni]))
        for a, b in iste:
            suma_cz = suma_cz + cz_mapa.get((a, b), 0.0)
        suma_readout = sum(readout.get(x, 0.0)
                           for x in aktivni)
        rezultati.append({
            "dodatni_izbaceni": v,
            "izbaceni": sorted(izbaceni),
            "velicine": velicine,
            "jaki": [grane_podaci[0][0], grane_podaci[1][0]],
            "readout_kandidata": readout.get(v),
            "suma_cz": suma_cz,
            "suma_readout": suma_readout,
            "suma_ukupno": suma_cz + suma_readout,
            "grane_podaci": grane_podaci,
            "aktivni": aktivni})
    rezultati = sorted(rezultati,
                       key=lambda x: x["suma_ukupno"])
    print("SEGMENT CIJELIH VAGA7575", len(rezultati))
    zapisi = []
    for redni in range(min(5, len(rezultati))):
        r = rezultati[redni]
        kolo = gradi_puno(r["grane_podaci"], iste,
                          maska_list, True)
        mjerenje = suma_kola(kolo, r["aktivni"], edges,
                             cz_mapa, readout)
        zapis = {"rang": redni,
                 "dodatni_izbaceni": r["dodatni_izbaceni"],
                 "izbaceni": r["izbaceni"],
                 "velicine": r["velicine"],
                 "jaki": r["jaki"],
                 "vaga_nula": 75, "vaga_jedan": 75,
                 "cz": mjerenje["cz"],
                 "dubina": mjerenje["dubina"],
                 "suma_cz": mjerenje["suma_cz_greske"],
                 "suma_readout":
                     mjerenje["suma_readout_greske"],
                 "suma_ukupno": mjerenje["suma_ukupno"],
                 "prezivljavanje":
                     mjerenje["prezivljavanje_ukupno"],
                 "najgore_cz_veze":
                     mjerenje["najgore_cz_veze"]}
        zapisi.append(zapis)
        print("SEGMENT RANG", redni,
              "dodatni izbaceni", r["dodatni_izbaceni"],
              "izbaceni", r["izbaceni"],
              "velicine", r["velicine"],
              "jaki", r["jaki"],
              "vaga 75 75 cz", zapis["cz"],
              "dubina", zapis["dubina"],
              "suma cz", round(zapis["suma_cz"], 6),
              "suma readout", round(zapis["suma_readout"], 6),
              "suma ukupno", round(zapis["suma_ukupno"], 6),
              "prezivljavanje",
              round(zapis["prezivljavanje"], 6))
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "master_izbaceni": master["izbaceni"],
             "iste_grlo": iste,
             "cijelih_vaga7575": len(rezultati),
             "top5": zapisi,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_vaga7575.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_vaga7575.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()