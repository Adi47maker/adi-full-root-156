# plod_14_lokalni_dokaz.py qp=1
# FULL ROOT PLOD 14 LOKALNI DOKAZ A B PUNO STABILIZER IZLAZ MASKA
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
from plod_14_master import grane_od_veza
from plod_14_master_kolo import napravi_veze, stablo_grane
from plod_14_puno_barrier import gradi_puno
from plod_14_puno_nivo1 import gradi_grana

N = 156
SHOTS = 20000

def dozvoljeni_izlazi(maska_list, grane, izbaceni):
    izlazi = []
    for izbor in range(4):
        bitovi = [0] * N
        for redni in range(2):
            okreni = (izbor >> redni) & 1
            for v in grane[redni]:
                bit = maska_list[v]
                if okreni:
                    bit = 1 - bit
                bitovi[v] = bit
        for v in izbaceni:
            bitovi[v] = 0
        tekst = ""
        for v in range(N - 1, -1, -1):
            tekst = tekst + str(bitovi[v])
        izlazi.append(tekst)
    return izlazi

def main():
    print("FULL ROOT PLOD 14 LOKALNI DOKAZ A B PUNO STABILIZER")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 LOKALNI DOKAZ qp=1")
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
    grane = grane_od_veza(veze, kubiti_svi)
    grane_podaci = []
    for redni in range(len(grane)):
        grana = grane[redni]
        jak, veze_stabla = stablo_grane(
            veze, cz_mapa, grana, grlo, readout)
        print("SEGMENT GRANA", redni,
              "velicina", len(grana),
              "jak kubit", jak,
              "veza stabla", len(veze_stabla))
        grane_podaci.append((jak, veze_stabla, grana))
    dozvoljeni = dozvoljeni_izlazi(maska_list, grane, izbaceni)
    for redni in range(len(dozvoljeni)):
        print("SEGMENT DOZVOLJENI IZLAZ", redni,
              "jedinica", dozvoljeni[redni].count("1"),
              "nula", dozvoljeni[redni].count("0"))
    kola = []
    kola.append(("A", gradi_grana(grane_podaci[0], maska_list)))
    kola.append(("B", gradi_grana(grane_podaci[1], maska_list)))
    kola.append(("PUNO", gradi_puno(
        grane_podaci, iste, maska_list, True)))
    from qiskit_aer import AerSimulator
    simulator = AerSimulator(method="stabilizer")
    zapisi = []
    for ime, kolo in kola:
        rezultat = simulator.run(kolo, shots=SHOTS).result()
        brojanja = rezultat.get_counts()
        sortirano = sorted(brojanja.items(),
                           key=lambda x: x[1], reverse=True)
        if ime == "A":
            dozvoljeni_kolo = [dozvoljeni[0], dozvoljeni[1]]
        elif ime == "B":
            dozvoljeni_kolo = [dozvoljeni[0], dozvoljeni[2]]
        else:
            dozvoljeni_kolo = dozvoljeni
        dobri = 0
        for izlaz, broj in brojanja.items():
            if izlaz in dozvoljeni_kolo:
                dobri = dobri + broj
        zapis = {"kolo": ime, "shots": SHOTS,
                 "razlicitih_izlaza": len(brojanja),
                 "dobri": dobri,
                 "losi": SHOTS - dobri,
                 "postotak_dobri": round(100.0 * dobri / SHOTS, 3),
                 "top": [[x[0], x[1]] for x in sortirano[:4]]}
        zapisi.append(zapis)
        print("SEGMENT KOLO", ime,
              "shots", SHOTS,
              "razlicitih izlaza", zapis["razlicitih_izlaza"],
              "dobri", dobri,
              "losi", zapis["losi"],
              "postotak dobri", zapis["postotak_dobri"])
        for izlaz, broj in sortirano[:4]:
            print("SEGMENT TOP", ime,
                  "broj", broj,
                  "jedinica", izlaz.count("1"),
                  "dozvoljen", izlaz in dozvoljeni_kolo)
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "master_izbaceni": master["izbaceni"],
             "iste_grlo": iste,
             "shots": SHOTS,
             "kola": zapisi,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_lokalni_dokaz.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_lokalni_dokaz.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()