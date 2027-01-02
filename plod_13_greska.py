# plod_13_greska.py qp=1
# FULL ROOT PLOD 13 GRESKA KOLA PO KALIBRACIJI ISPRAVLJENO
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
from collections import deque

N = 156

def prezivljavanje(readout, kubiti):
    proizvod = 1.0
    zbir = 0.0
    for v in kubiti:
        if v in readout:
            proizvod = proizvod * (1.0 - readout[v])
            zbir = zbir + readout[v]
    return proizvod, zbir

def roditelji_bfs(veze, pocetak, dozvoljeni):
    roditelj = {}
    daljina = {}
    daljina[pocetak] = 0
    red_cek = deque()
    red_cek.append(pocetak)
    vidjeni = set()
    vidjeni.add(pocetak)
    while red_cek:
        v = red_cek.popleft()
        for u in sorted(veze[v]):
            if u in dozvoljeni and u not in vidjeni:
                vidjeni.add(u)
                roditelj[u] = v
                daljina[u] = daljina[v] + 1
                red_cek.append(u)
    return roditelj, daljina

def main():
    print("FULL ROOT PLOD 13 GRESKA KOLA PO KALIBRACIJI ISPRAVLJENO")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 13 GRESKA qp=1")
    pocetak_vrijeme = time.time()
    with open("kalibracija_svjeza.json", encoding="utf-8") as f:
        kalibracija = json.load(f)
    print("kalibracija kljucevi vrha",
          sorted([str(k) for k in kalibracija.keys()]))
    cz = kalibracija.get("cz_greska")
    print("SEGMENT CZ tip", type(cz).__name__)
    cz_mapa = {}
    if isinstance(cz, dict):
        print("SEGMENT CZ duzina", len(cz))
        prvi = list(cz.items())[:5]
        for kljuc, vrijednost in prvi:
            print("cz zapis", kljuc, vrijednost)
        for kljuc, vrijednost in cz.items():
            dijelovi = str(kljuc).replace("_", "-").split("-")
            if len(dijelovi) == 2:
                try:
                    a = int(dijelovi[0])
                    b = int(dijelovi[1])
                except ValueError:
                    continue
                if isinstance(vrijednost, (int, float)):
                    cz_mapa[(a, b)] = vrijednost
                    cz_mapa[(b, a)] = vrijednost
                elif isinstance(vrijednost, dict):
                    for ime in ["greska", "error", "cz", "vrijednost"]:
                        if ime in vrijednost and isinstance(
                                vrijednost[ime], (int, float)):
                            cz_mapa[(a, b)] = vrijednost[ime]
                            cz_mapa[(b, a)] = vrijednost[ime]
    elif isinstance(cz, list):
        print("SEGMENT CZ duzina", len(cz))
        for zapis_cz in cz[:5]:
            print("cz zapis", zapis_cz)
    print("SEGMENT CZ procitano veza", len(cz_mapa) // 2)
    kubiti = kalibracija["kubiti"]
    readout = {}
    t1 = {}
    t2 = {}
    bez_readout = []
    bez_t1 = []
    bez_t2 = []
    for kljuc, vrijednost in kubiti.items():
        v = int(kljuc)
        if isinstance(vrijednost.get("readout"), (int, float)):
            readout[v] = vrijednost["readout"]
        else:
            bez_readout.append(v)
        if isinstance(vrijednost.get("t1"), (int, float)):
            t1[v] = vrijednost["t1"]
        else:
            bez_t1.append(v)
        if isinstance(vrijednost.get("t2"), (int, float)):
            t2[v] = vrijednost["t2"]
        else:
            bez_t2.append(v)
    print("readout izvadjeno", len(readout),
          "bez readout", bez_readout)
    print("t1 izvadjeno", len(t1), "bez t1", bez_t1)
    print("t2 izvadjeno", len(t2), "bez t2", bez_t2)
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    backend = zapis_graf["backendi"][0]
    edges = []
    for e in backend["edges"]:
        edges.append((e[0], e[1]))
    with open("plod_13_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    iste = plod["iste_veze"]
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
    grlo = []
    for a, b in iste:
        grlo.append(a)
        grlo.append(b)
    zapisi = []
    sve_veze_kola = []
    for kolo in plod["kola"]:
        grana = []
        for sloj in kolo["slojevi"]:
            for v in sloj:
                grana.append(v)
        jak = kolo["jak_kubit"]
        roditelj, daljina = roditelji_bfs(veze, jak, set(grana))
        veze_grane = []
        for u in sorted(roditelj.keys()):
            veze_grane.append([roditelj[u], u])
            sve_veze_kola.append([roditelj[u], u])
        proizvod, zbir = prezivljavanje(readout, grana)
        ime = "A" if kolo["kolo"] == 0 else "B"
        najgori = sorted([v for v in grana if v in readout],
                         key=lambda v: -readout[v])[:10]
        print("SEGMENT", ime,
              "kubita", len(grana),
              "readout zbir", round(zbir, 6),
              "prezivljavanje readout",
              round(proizvod, 6),
              "posto", round(proizvod * 100, 3))
        print("SEGMENT", ime, "najgori readout 10", najgori)
        print("SEGMENT", ime, "njihove greske",
              [round(readout[v], 6) for v in najgori])
        cz_proizvod = 1.0
        cz_zbir = 0.0
        cz_nadjeno = 0
        for a, b in veze_grane:
            if (a, b) in cz_mapa:
                cz_proizvod = cz_proizvod * (1.0 - cz_mapa[(a, b)])
                cz_zbir = cz_zbir + cz_mapa[(a, b)]
                cz_nadjeno = cz_nadjeno + 1
        print("SEGMENT", ime, "cz veza nadjeno", cz_nadjeno,
              "od", len(veze_grane),
              "cz zbir", round(cz_zbir, 6),
              "prezivljavanje cz", round(cz_proizvod, 6))
        zapisi.append({"ime": ime, "kubita": len(grana),
                       "readout_zbir": zbir,
                       "prezivljavanje": proizvod,
                       "najgori_readout": najgori,
                       "cz_nadjeno": cz_nadjeno,
                       "cz_zbir": cz_zbir,
                       "cz_prezivljavanje": cz_proizvod})
    for a, b in iste:
        sve_veze_kola.append([a, b])
    proizvod_grlo, zbir_grlo = prezivljavanje(readout, grlo)
    print("SEGMENT P grlo kubiti", grlo,
          "readout zbir", round(zbir_grlo, 6),
          "prezivljavanje", round(proizvod_grlo, 6))
    proizvod_f, zbir_f = prezivljavanje(readout, list(range(N)))
    print("SEGMENT F svih 156 readout zbir",
          round(zbir_f, 6),
          "prezivljavanje readout",
          round(proizvod_f, 8),
          "posto", round(proizvod_f * 100, 5))
    cz_proizvod_f = 1.0
    cz_zbir_f = 0.0
    cz_nadjeno_f = 0
    for a, b in sve_veze_kola:
        if (a, b) in cz_mapa:
            cz_proizvod_f = cz_proizvod_f * (1.0 - cz_mapa[(a, b)])
            cz_zbir_f = cz_zbir_f + cz_mapa[(a, b)]
            cz_nadjeno_f = cz_nadjeno_f + 1
    print("SEGMENT F cz veza nadjeno", cz_nadjeno_f,
          "od", len(sve_veze_kola),
          "cz zbir", round(cz_zbir_f, 6),
          "prezivljavanje cz", round(cz_proizvod_f, 6),
          "posto", round(cz_proizvod_f * 100, 3))
    if t2:
        poredak_t2 = sorted(t2.keys(), key=lambda v: t2[v])
        print("SEGMENT T2 najkraci kubit", poredak_t2[0],
              "t2", t2[poredak_t2[0]],
              "t1", t1.get(poredak_t2[0]))
        print("SEGMENT T2 najkracjih 10", poredak_t2[:10])
        print("SEGMENT T2 njihove vrijednosti",
              [round(t2[v], 2) for v in poredak_t2[:10]])
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "maska_broj": plod["maska_broj"],
             "grane": zapisi,
             "grlo": {"kubiti": grlo,
                      "readout_zbir": zbir_grlo,
                      "prezivljavanje": proizvod_grlo},
             "F": {"readout_zbir": zbir_f,
                   "prezivljavanje": proizvod_f,
                   "cz_nadjeno": cz_nadjeno_f,
                   "cz_zbir": cz_zbir_f,
                   "cz_prezivljavanje": cz_proizvod_f},
             "bez_readout": bez_readout,
             "bez_t1": bez_t1, "bez_t2": bez_t2,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "kubit 146 po mjerenju tog dana",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_13_greska.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_13_greska.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()