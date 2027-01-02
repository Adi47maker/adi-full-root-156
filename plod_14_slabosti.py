# plod_14_slabosti.py qp=1
# FULL ROOT PLOD 14 SVE SLABOSTI ODJEDNOM GDJE SU GRESKE ZAOSTALE
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import math
import os
import subprocess
import time

N = 156

def main():
    print("FULL ROOT PLOD 14 SVE SLABOSTI ODJEDNOM")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 SLABOSTI qp=1")
    pocetak_vrijeme = time.time()
    slabosti = []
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
    susjedi = {}
    for i in range(N):
        susjedi[i] = []
    for a, b in edges:
        susjedi[a].append(b)
        susjedi[b].append(a)
    print("SEGMENT OSNOVA kubita", N,
          "veza", len(edges),
          "vaga nula", maska_list.count(0),
          "jedan", maska_list.count(1),
          "iste", iste)
    mrtve = []
    for a, b in edges:
        if cz_mapa[(a, b)] >= 1.0:
            mrtve.append([a, b, cz_mapa[(a, b)]])
            slabosti.append(["MRTVA VEZA", a, b, cz_mapa[(a, b)]])
    print("SEGMENT 1 MRTVE VEZE ukupno", len(mrtve), mrtve)
    veze_po_gresci = []
    for a, b in edges:
        veze_po_gresci.append([cz_mapa[(a, b)], a, b])
    veze_po_gresci.sort(reverse=True)
    print("SEGMENT 2 NAJGORE CZ VEZE prvih 10",
          veze_po_gresci[:10])
    for greska, a, b in veze_po_gresci:
        if 0.02 <= greska < 1.0:
            slabosti.append(["SKUPA VEZA", a, b, greska])
    kubiti_po_readoutu = []
    for v in range(N):
        if v in readout:
            kubiti_po_readoutu.append([readout[v], v,
                                       maska_list[v]])
    kubiti_po_readoutu.sort(reverse=True)
    print("SEGMENT 3 NAJGORI READOUT prvih 10",
          kubiti_po_readoutu[:10])
    for greska, v, bit in kubiti_po_readoutu:
        if greska >= 0.01:
            slabosti.append(["LOS READOUT", v, bit, greska])
    listovi = []
    for v in range(N):
        if len(susjedi[v]) == 1:
            u = susjedi[v][0]
            listovi.append([v, u, cz_mapa[(v, u)],
                            readout.get(v), maska_list[v]])
            slabosti.append(["LIST JEDAN SUSJED", v, u,
                             cz_mapa[(v, u)]])
    print("SEGMENT 4 LISTOVI jedan susjed ukupno",
          len(listovi), listovi)
    zamke = []
    for v in range(N):
        putevi = []
        for u in susjedi[v]:
            putevi.append(cz_mapa[(v, u)])
        zivi = [g for g in putevi if g < 1.0]
        if not zivi:
            zamke.append([v, "svi putevi mrtvi", putevi])
            slabosti.append(["ZAMKA SVI MRTVI", v, putevi])
        elif min(zivi) >= 0.05:
            zamke.append([v, "najjeftiniji put skup",
                          min(zivi), putevi])
            slabosti.append(["ZAMKA SKUP PUT", v, min(zivi)])
        elif len(zivi) == 1 and len(putevi) > 1:
            zamke.append([v, "samo jedan ziv put",
                          min(zivi), putevi])
            slabosti.append(["ZAMKA JEDAN ZIV PUT", v,
                             min(zivi)])
    print("SEGMENT 5 ZAMKE ukupno", len(zamke), zamke)
    grlo = []
    for a, b in iste:
        grlo.append(a)
        grlo.append(b)
        print("SEGMENT 6 GRLO VEZA", a, b,
              "cz", cz_mapa[(a, b)],
              "readout", readout.get(a), readout.get(b),
              "bitovi", maska_list[a], maska_list[b])
        if cz_mapa[(a, b)] >= 0.02:
            slabosti.append(["GRLO SKUPA VEZA", a, b,
                             cz_mapa[(a, b)]])
    for v in grlo:
        if readout.get(v, 0) >= 0.01:
            slabosti.append(["GRLO LOS READOUT", v,
                             readout.get(v)])
    for izbaceni in [[146], [146, 120], [146, 112],
                     [146, 120, 112]]:
        nula = 0
        jedan = 0
        for v in range(N):
            if v in izbaceni:
                continue
            if maska_list[v] == 0:
                nula = nula + 1
            else:
                jedan = jedan + 1
        print("SEGMENT 7 VAGA izbaceni", izbaceni,
              "kubita", N - len(izbaceni),
              "nula", nula, "jedan", jedan,
              "razlika", abs(nula - jedan))
        if abs(nula - jedan) > 1:
            slabosti.append(["VAGA NAGIB", izbaceni,
                             nula, jedan])
    for v in [154, 10, 78]:
        print("SEGMENT 8 JAKI I CENTAR kubit", v,
              "bit", maska_list[v],
              "readout", readout.get(v),
              "susjedi", [[cz_mapa[(v, u)], u]
                           for u in sorted(susjedi[v])])
    ocekivani_fajlovi = [
        "plod_14_komande.json", "plod_14_stablo.json",
        "plod_14_obilazak.json", "plod_14_bez120.json",
        "plod_14_mrtve.json", "plod_13_14.json",
        "spirala_kola.png", "kalibracija_svjeza.json",
        "graf_uzivo.json"]
    fale = []
    for ime in ocekivani_fajlovi:
        if not os.path.exists(ime):
            fale.append(ime)
            slabosti.append(["FALI FAJL", ime])
    print("SEGMENT 9 FAJLOVI fale", fale)
    try:
        izlaz = subprocess.run(
            ["git", "status", "--porcelain"],
            capture_output=True, text=True, timeout=30)
        git_linije = [l for l in izlaz.stdout.splitlines()
                      if l.strip()]
    except Exception as greska_git:
        git_linije = ["git greska " + str(greska_git)]
    print("SEGMENT 10 GIT ne-gitovano", git_linije)
    for linija in git_linije:
        slabosti.append(["GIT NE-GITOVANO", linija])
    print("SEGMENT SLABOSTI UKUPNO", len(slabosti))
    for i in range(len(slabosti)):
        print("SEGMENT SLABOST", i + 1, slabosti[i])
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "mrtve_veze": mrtve,
             "najgore_cz_veze": veze_po_gresci[:10],
             "najgori_readout": kubiti_po_readoutu[:10],
             "listovi": listovi,
             "zamke": zamke,
             "slabosti": slabosti,
             "slabosti_ukupno": len(slabosti),
             "pravilo": "greska se ispravlja razradjuje nadogradjuje",
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_slabosti.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_slabosti.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()