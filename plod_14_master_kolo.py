# plod_14_master_kolo.py qp=1
# FULL ROOT PLOD 14 MASTER KOLO A B PUNO BEZ SLANJA NA HARDVER
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import math
import time
from plod_14_master import grane_od_veza, roditelji_dijkstra

N = 156

def napravi_veze(edges, iste_skup, izbaceni, cz_mapa):
    kubiti_svi = [v for v in range(N) if v not in izbaceni]
    veze = {}
    for i in kubiti_svi:
        veze[i] = []
    for a, b in edges:
        if a in izbaceni or b in izbaceni:
            continue
        if (a, b) in iste_skup:
            continue
        if cz_mapa[(a, b)] >= 1.0:
            continue
        veze[a].append(b)
        veze[b].append(a)
    return kubiti_svi, veze

def stablo_grane(veze, cz_mapa, grana, grlo, readout):
    kandidati = [v for v in grana
                  if v not in grlo and v in readout]
    if not kandidati:
        return None, []
    jak = min(kandidati, key=lambda v: readout[v])
    roditelj, koraci = roditelji_dijkstra(
        veze, cz_mapa, jak, set(grana))
    veze_stabla = []
    for u in sorted(roditelj.keys(),
                    key=lambda u: koraci[u]):
        veze_stabla.append([roditelj[u], u])
    return jak, veze_stabla

def gradi_kolo(ime, grane_podaci, iste, maska_list,
               edges_skup, cz_mapa):
    from qiskit import QuantumCircuit
    kolo = QuantumCircuit(N, N)
    cx_broj = 0
    cz_broj = 0
    x_broj = 0
    h_broj = 0
    mrtve_u_kolu = []
    veze_koje_nisu_u_grafu = []
    for jak, veze_stabla, grana in grane_podaci:
        kolo.h(jak)
        h_broj = h_broj + 1
        for a, b in veze_stabla:
            if (a, b) not in edges_skup and (b, a) not in edges_skup:
                veze_koje_nisu_u_grafu.append([a, b])
            if cz_mapa[(a, b)] >= 1.0:
                mrtve_u_kolu.append([a, b])
            kolo.cx(a, b)
            cx_broj = cx_broj + 1
        for v in grana:
            if maska_list[v] == 1:
                kolo.x(v)
                x_broj = x_broj + 1
    for a, b in iste:
        if (a, b) not in edges_skup and (b, a) not in edges_skup:
            veze_koje_nisu_u_grafu.append([a, b])
        if cz_mapa[(a, b)] >= 1.0:
            mrtve_u_kolu.append([a, b])
        kolo.cz(a, b)
        cz_broj = cz_broj + 1
    kolo.measure(range(N), range(N))
    zapis = {"ime": ime,
             "dubina": kolo.depth(),
             "cx": cx_broj, "cz": cz_broj,
             "x": x_broj, "h": h_broj,
             "mrtve_u_kolu": mrtve_u_kolu,
             "veze_koje_nisu_u_grafu": veze_koje_nisu_u_grafu,
             "posteno": (len(mrtve_u_kolu) == 0 and
                         len(veze_koje_nisu_u_grafu) == 0)}
    print("SEGMENT KOLO", ime,
          "dubina", zapis["dubina"],
          "cx", cx_broj, "cz", cz_broj,
          "x", x_broj, "h", h_broj,
          "mrtve u kolu", mrtve_u_kolu,
          "veze koje nisu u grafu", veze_koje_nisu_u_grafu,
          "posteno", zapis["posteno"])
    return zapis

def main():
    print("FULL ROOT PLOD 14 MASTER KOLO A B PUNO")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 14 MASTER KOLO qp=1")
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
          "zbir", master["zbir"])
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
    edges_skup = set(edges)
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
    print("SEGMENT GRANE velicine", [len(g) for g in grane])
    grane_podaci = []
    for redni in range(len(grane)):
        grana = grane[redni]
        jak, veze_stabla = stablo_grane(
            veze, cz_mapa, grana, grlo, readout)
        nula = 0
        jedan = 0
        for v in grana:
            if maska_list[v] == 0:
                nula = nula + 1
            else:
                jedan = jedan + 1
        print("SEGMENT GRANA", redni,
              "velicina", len(grana),
              "jak kubit", jak,
              "vaga nula", nula, "jedan", jedan,
              "veza stabla", len(veze_stabla))
        grane_podaci.append((jak, veze_stabla, grana))
    kola = []
    kola.append(gradi_kolo(
        "A", [grane_podaci[0]], [], maska_list,
        edges_skup, cz_mapa))
    kola.append(gradi_kolo(
        "B", [grane_podaci[1]], [], maska_list,
        edges_skup, cz_mapa))
    kola.append(gradi_kolo(
        "PUNO", grane_podaci, iste, maska_list,
        edges_skup, cz_mapa))
    sve_posteno = True
    for kolo in kola:
        if not kolo["posteno"]:
            sve_posteno = False
    print("SEGMENT SVA KOLA POSTENO", sve_posteno)
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "plod": 14,
             "master_izbaceni": master["izbaceni"],
             "grane_velicine": [len(g) for g in grane],
             "jaki": [podatak[0] for podatak in grane_podaci],
             "kola": kola,
             "sva_kola_posteno": sve_posteno,
             "pravilo": "svaka greska ispravlja promatra razradjuje nadogradjuje",
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "svjeza kalibracija na dan slanja",
                          "slanje samo na komandu"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_14_master_kolo.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_14_master_kolo.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()