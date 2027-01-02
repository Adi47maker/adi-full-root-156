# kola_grane_plod.py qp=1
# FULL ROOT DEBLO GRANE KOLA PLOD JAK KUBIT READOUT KUBITI
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
from collections import deque

N = 156
CENTAR = 78
KUBIT_PAZI = 146

def veze_bez_grla(edges, iste):
    iste_skup = set()
    for a, b in iste:
        iste_skup.add((a, b))
        iste_skup.add((b, a))
    veze = {}
    for i in range(N):
        veze[i] = []
    for a, b in edges:
        if (a, b) in iste_skup:
            continue
        veze[a].append(b)
        veze[b].append(a)
    return veze

def grane_od_veza(veze):
    vidjeni = set()
    grane = []
    for pocetak in range(N):
        if pocetak in vidjeni:
            continue
        grana = []
        red_cek = deque()
        red_cek.append(pocetak)
        vidjeni.add(pocetak)
        while red_cek:
            v = red_cek.popleft()
            grana.append(v)
            for u in veze[v]:
                if u not in vidjeni:
                    vidjeni.add(u)
                    red_cek.append(u)
        grane.append(sorted(grana))
    grane.sort(key=lambda g: -len(g))
    return grane

def bfs_red(veze, pocetak, dozvoljeni):
    red = []
    vidjeni = set()
    red_cek = deque()
    red_cek.append(pocetak)
    vidjeni.add(pocetak)
    while red_cek:
        v = red_cek.popleft()
        red.append(v)
        for u in sorted(veze[v]):
            if u in dozvoljeni and u not in vidjeni:
                vidjeni.add(u)
                red_cek.append(u)
    return red

def udaljenost_od_grla(veze_sve, grlo_kubiti):
    daljina = {}
    red_cek = deque()
    for v in grlo_kubiti:
        daljina[v] = 0
        red_cek.append(v)
    while red_cek:
        v = red_cek.popleft()
        for u in veze_sve[v]:
            if u not in daljina:
                daljina[u] = daljina[v] + 1
                red_cek.append(u)
    return daljina

def main():
    print("FULL ROOT DEBLO GRANE KOLA PLOD JAK KUBIT READOUT KUBITI")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("KOLA GRANE PLOD READOUT qp=1")
    pocetak_vrijeme = time.time()
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    backend = zapis_graf["backendi"][0]
    edges = []
    for e in backend["edges"]:
        edges.append((e[0], e[1]))
    print("cip veza", len(edges))
    veze_sve = {}
    for i in range(N):
        veze_sve[i] = []
    for a, b in edges:
        veze_sve[a].append(b)
        veze_sve[b].append(a)
    stepen = {}
    for i in range(N):
        stepen[i] = len(veze_sve[i])
    with open("kalibracija_svjeza.json", encoding="utf-8") as f:
        kalibracija = json.load(f)
    print("kalibracija kljucevi vrha",
          sorted([str(k) for k in kalibracija.keys()]))
    kubiti = kalibracija["kubiti"]
    print("SEGMENT KORJEN kubita u kalibraciji", len(kubiti))
    readout = {}
    t1 = {}
    t2 = {}
    for kljuc, vrijednost in kubiti.items():
        v = int(kljuc)
        if "readout" in vrijednost:
            readout[v] = vrijednost["readout"]
        if "t1" in vrijednost:
            t1[v] = vrijednost["t1"]
        if "t2" in vrijednost:
            t2[v] = vrijednost["t2"]
    print("SEGMENT KORJEN readout izvadjeno", len(readout))
    fale = []
    for v in range(N):
        if v not in readout:
            fale.append(v)
    print("SEGMENT KORJEN kubiti bez readout", len(fale), fale)
    if readout:
        poredak = sorted(readout.keys(),
                         key=lambda v: readout[v])
        print("SEGMENT KORJEN najjaci po readout 10",
              poredak[:10])
        print("SEGMENT KORJEN njihove readout greske",
              [readout[v] for v in poredak[:10]])
        print("SEGMENT KORJEN najslabiji po readout 10",
              poredak[-10:])
        print("SEGMENT KORJEN njihove readout greske",
              [readout[v] for v in poredak[-10:]])
    if CENTAR in readout:
        print("SEGMENT DEBLO readout centra", CENTAR,
              readout[CENTAR])
    else:
        print("SEGMENT DEBLO centar bez readout", CENTAR)
    if KUBIT_PAZI in readout:
        print("SEGMENT KORJEN readout kubita 146",
              readout[KUBIT_PAZI])
    else:
        print("SEGMENT KORJEN kubit 146 bez readout")
    with open("maska_master_172.json", encoding="utf-8") as f:
        master = json.load(f)
    maske = master["maske"]
    print("maski na vrhu iz mastera", len(maske))
    zapisi = []
    for zapis_maske in maske:
        broj = zapis_maske["broj"]
        iste = zapis_maske["iste_veze"]
        grlo_kubiti = []
        for a, b in iste:
            grlo_kubiti.append(a)
            grlo_kubiti.append(b)
        grlo_skup = set(grlo_kubiti)
        daljina_grlo = udaljenost_od_grla(veze_sve, grlo_kubiti)
        veze = veze_bez_grla(edges, iste)
        grane = grane_od_veza(veze)
        kola = []
        zbir_jakih = 0
        jakih_sa_readout = 0
        for redni in range(len(grane)):
            grana = grane[redni]
            kandidati = []
            for v in grana:
                if v not in grlo_skup and v in readout:
                    kandidati.append(v)
            if not kandidati:
                for v in grana:
                    if v in readout:
                        kandidati.append(v)
            if kandidati:
                def snaga(v):
                    vrijednost = readout[v]
                    vrijednost = vrijednost + 0.001 * (3 - stepen[v])
                    vrijednost = vrijednost - 0.0005 * daljina_grlo[v]
                    return vrijednost
                jak = min(kandidati, key=snaga)
                zbir_jakih = zbir_jakih + readout[jak]
                jakih_sa_readout = jakih_sa_readout + 1
            else:
                jak = grana[0]
            red_komandi = bfs_red(veze, jak, set(grana))
            kola.append({"kolo": redni,
                         "velicina_grane": len(grana),
                         "jak_kubit": jak,
                         "readout_jakog": readout.get(jak),
                         "t1_jakog": t1.get(jak),
                         "t2_jakog": t2.get(jak),
                         "stepen_jakog": stepen[jak],
                         "daljina_jakog_od_grla": daljina_grlo[jak],
                         "dira_centar": CENTAR in grana,
                         "red_komandi_prvih_10": red_komandi[:10],
                         "red_komandi_duzina": len(red_komandi)})
        grlo_zbir = 0
        grlo_sa_readout = 0
        for v in grlo_kubiti:
            if v in readout:
                grlo_zbir = grlo_zbir + readout[v]
                grlo_sa_readout = grlo_sa_readout + 1
        grlo_najgori = None
        najgora_vrijednost = -1
        for v in grlo_kubiti:
            if v in readout and readout[v] > najgora_vrijednost:
                najgora_vrijednost = readout[v]
                grlo_najgori = v
        plod_zbir = grlo_zbir + zbir_jakih
        zapis = {"broj": broj,
                 "iste_veze": iste,
                 "broj_grana": len(grane),
                 "velicine_grana": [len(g) for g in grane],
                 "kola": kola,
                 "grlo_kubiti": grlo_kubiti,
                 "grlo_readout_zbir": grlo_zbir,
                 "grlo_sa_readout": grlo_sa_readout,
                 "grlo_najgori_kubit": grlo_najgori,
                 "zbir_jakih_readout": zbir_jakih,
                 "jakih_sa_readout": jakih_sa_readout,
                 "plod_zbir": plod_zbir}
        zapisi.append(zapis)
        print("SEGMENT GRANE maska", broj,
              "grana", len(grane),
              "velicine", zapis["velicine_grana"])
        print("SEGMENT KOLA maska", broj,
              "jaki kubiti", [k["jak_kubit"] for k in kola],
              "readout jakih",
              [k["readout_jakog"] for k in kola],
              "grlo_zbir", grlo_zbir,
              "grlo_sa_readout", grlo_sa_readout, "od 8",
              "plod_zbir", plod_zbir,
              "grlo_najgori", grlo_najgori)
    rang = sorted(zapisi,
                  key=lambda z: (-z["grlo_sa_readout"],
                                 z["plod_zbir"]))
    for mjesto in range(len(rang)):
        z = rang[mjesto]
        print("SEGMENT PLOD rang", mjesto + 1,
              "maska", z["broj"],
              "grana", z["broj_grana"],
              "plod_zbir", z["plod_zbir"],
              "grlo_zbir", z["grlo_readout_zbir"],
              "grlo_sa_readout", z["grlo_sa_readout"],
              "iste", z["iste_veze"])
    najbolja = rang[0]
    print("SEGMENT PLOD NAJJACI PLOD maska", najbolja["broj"])
    print("SEGMENT PLOD njene iste veze", najbolja["iste_veze"])
    for kolo in najbolja["kola"]:
        print("SEGMENT PLOD kolo", kolo["kolo"],
              "velicina", kolo["velicina_grane"],
              "jak kubit", kolo["jak_kubit"],
              "readout", kolo["readout_jakog"],
              "t1", kolo["t1_jakog"],
              "t2", kolo["t2_jakog"],
              "stepen", kolo["stepen_jakog"],
              "daljina od grla", kolo["daljina_jakog_od_grla"],
              "dira centar", kolo["dira_centar"],
              "red komandi prvih 10",
              kolo["red_komandi_prvih_10"])
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1,
             "readout_izvadjeno": len(readout),
             "kubiti_bez_readout": fale,
             "maske_grane_kola": zapisi,
             "rang_brojevi": [z["broj"] for z in rang],
             "najjaci_plod_maska": najbolja["broj"],
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "kubit 146 po mjerenju tog dana",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("kola_grane_plod.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno kola_grane_plod.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()