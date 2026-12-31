# kola_grane_plod.py qp=1
# FULL ROOT DEBLO GRANE KOLA PLOD JAK KUBIT SVAKOM KOLU
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
from collections import deque

N = 156
CENTAR = 78
KUBIT_PAZI = 146

def nadji_liste(objekat, putanja, nadjeno):
    if isinstance(objekat, dict):
        for kljuc, vrijednost in objekat.items():
            nadji_liste(vrijednost,
                        putanja + "/" + str(kljuc), nadjeno)
    elif isinstance(objekat, list):
        if len(objekat) in (N, 176):
            sve_brojevi = True
            for v in objekat:
                if not isinstance(v, (int, float)):
                    sve_brojevi = False
            if sve_brojevi:
                nadjeno.append((putanja, list(objekat)))
        sve_rjecnici = len(objekat) > 0
        for v in objekat:
            if not isinstance(v, dict):
                sve_rjecnici = False
        if sve_rjecnici and len(objekat) >= 100:
            for kljuc in objekat[0].keys():
                ime = str(kljuc).lower()
                if "readout" in ime or "error" in ime:
                    vrijednosti = []
                    for v in objekat:
                        if kljuc in v:
                            vrijednosti.append(v[kljuc])
                    if len(vrijednosti) >= 100:
                        nadjeno.append(
                            (putanja + "/" + str(kljuc),
                             vrijednosti))
        for i in range(len(objekat)):
            nadji_liste(objekat[i],
                        putanja + "[" + str(i) + "]",
                        nadjeno)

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
    print("FULL ROOT DEBLO GRANE KOLA PLOD JAK KUBIT SVAKOM KOLU")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("KOLA GRANE PLOD NADOGRADJENA qp=1")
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
    with open("maska_master_172.json", encoding="utf-8") as f:
        master = json.load(f)
    maske = master["maske"]
    print("maski na vrhu iz mastera", len(maske))
    with open("kalibracija_svjeza.json", encoding="utf-8") as f:
        kalibracija = json.load(f)
    if isinstance(kalibracija, dict):
        print("kalibracija kljucevi vrha",
              sorted(kalibracija.keys()))
    else:
        print("kalibracija tip", type(kalibracija).__name__,
              "duzina", len(kalibracija))
    nadjeno = []
    nadji_liste(kalibracija, "", nadjeno)
    print("SEGMENT KORJEN nadjeno lista brojeva", len(nadjeno))
    readout = None
    for putanja, vrijednosti in nadjeno:
        print("lista putanja", putanja,
              "duzina", len(vrijednosti),
              "prvih 5", vrijednosti[:5])
        if readout is None and len(vrijednosti) == N:
            if "readout" in putanja.lower():
                readout = vrijednosti
                print("SEGMENT KORJEN izabrana readout lista",
                      putanja)
    if readout is None:
        for putanja, vrijednosti in nadjeno:
            if len(vrijednosti) == N:
                readout = vrijednosti
                print("SEGMENT KORJEN readout uzet po duzini 156",
                      putanja)
                break
    if readout is None:
        print("SEGMENT KORJEN readout lista od 156 nije nadjena")
        print("jak kubit se bira po stepenu i daljini od grla")
    else:
        poredak = sorted(range(N), key=lambda v: readout[v])
        print("SEGMENT KORJEN najjaci po readout 10",
              poredak[:10])
        print("SEGMENT KORJEN njihove readout greske",
              [readout[v] for v in poredak[:10]])
        print("SEGMENT DEBLO readout centra", CENTAR,
              readout[CENTAR])
        print("SEGMENT KORJEN readout kubita 146",
              readout[KUBIT_PAZI])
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
        for redni in range(len(grane)):
            grana = grane[redni]
            kandidati = []
            for v in grana:
                if v not in grlo_skup:
                    kandidati.append(v)
            if not kandidati:
                kandidati = list(grana)
            def snaga(v):
                if readout is not None:
                    vrijednost = readout[v]
                else:
                    vrijednost = 0
                vrijednost = vrijednost + 0.001 * (3 - stepen[v])
                vrijednost = vrijednost - 0.0005 * daljina_grlo[v]
                return vrijednost
            jak = min(kandidati, key=snaga)
            if readout is not None:
                zbir_jakih = zbir_jakih + readout[jak]
            red_komandi = bfs_red(veze, jak, set(grana))
            kola.append({"kolo": redni,
                         "velicina_grane": len(grana),
                         "jak_kubit": jak,
                         "readout_jakog": readout[jak] if readout else None,
                         "stepen_jakog": stepen[jak],
                         "daljina_jakog_od_grla": daljina_grlo[jak],
                         "dira_centar": CENTAR in grana,
                         "red_komandi_prvih_10": red_komandi[:10],
                         "red_komandi_duzina": len(red_komandi)})
        if readout is not None:
            grlo_zbir = 0
            for v in grlo_kubiti:
                grlo_zbir = grlo_zbir + readout[v]
            grlo_najgori = max(grlo_kubiti,
                               key=lambda v: readout[v])
            plod_zbir = grlo_zbir + zbir_jakih
        else:
            grlo_zbir = None
            grlo_najgori = None
            plod_zbir = None
        zapis = {"broj": broj,
                 "iste_veze": iste,
                 "broj_grana": len(grane),
                 "velicine_grana": [len(g) for g in grane],
                 "kola": kola,
                 "grlo_kubiti": grlo_kubiti,
                 "grlo_readout_zbir": grlo_zbir,
                 "grlo_najgori_kubit": grlo_najgori,
                 "zbir_jakih_readout": zbir_jakih,
                 "plod_zbir": plod_zbir}
        zapisi.append(zapis)
        print("SEGMENT GRANE maska", broj,
              "grana", len(grane),
              "velicine", zapis["velicine_grana"])
        print("SEGMENT KOLA maska", broj,
              "jaki kubiti", [k["jak_kubit"] for k in kola],
              "grlo_zbir", grlo_zbir,
              "plod_zbir", plod_zbir,
              "grlo_najgori", grlo_najgori)
    if readout is not None:
        rang = sorted(zapisi, key=lambda z: z["plod_zbir"])
    else:
        rang = zapisi
    for mjesto in range(len(rang)):
        z = rang[mjesto]
        print("SEGMENT PLOD rang", mjesto + 1,
              "maska", z["broj"],
              "grana", z["broj_grana"],
              "plod_zbir", z["plod_zbir"],
              "grlo_zbir", z["grlo_readout_zbir"],
              "iste", z["iste_veze"])
    najbolja = rang[0]
    print("SEGMENT PLOD NAJJACI PLOD maska", najbolja["broj"])
    print("SEGMENT PLOD njene iste veze", najbolja["iste_veze"])
    for kolo in najbolja["kola"]:
        print("SEGMENT PLOD kolo", kolo["kolo"],
              "velicina", kolo["velicina_grane"],
              "jak kubit", kolo["jak_kubit"],
              "readout", kolo["readout_jakog"],
              "stepen", kolo["stepen_jakog"],
              "daljina od grla", kolo["daljina_jakog_od_grla"],
              "dira centar", kolo["dira_centar"],
              "red komandi prvih 10",
              kolo["red_komandi_prvih_10"])
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1,
             "readout_nadjen": readout is not None,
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