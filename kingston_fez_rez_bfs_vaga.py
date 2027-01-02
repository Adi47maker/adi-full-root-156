# kingston_fez_rez_bfs_vaga.py qp=1
# FULL ROOT KINGSTON FEZ REZ BFS VAGA
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
from collections import deque

N = 156
VAGA = 78
CENTAR = 78

def veze_od_edges(edges):
    veze = {}
    for i in range(N):
        veze[i] = []
    for a, b in edges:
        veze[a].append(b)
        veze[b].append(a)
    return veze

def bfs(veze, pocetak):
    daljina = {}
    daljina[pocetak] = 0
    red = [pocetak]
    red_cek = deque()
    red_cek.append(pocetak)
    while red_cek:
        v = red_cek.popleft()
        for u in sorted(veze[v]):
            if u not in daljina:
                daljina[u] = daljina[v] + 1
                red.append(u)
                red_cek.append(u)
    return daljina, red

def razlicite(maska_list, edges):
    zbir = 0
    for a, b in edges:
        if maska_list[a] != maska_list[b]:
            zbir = zbir + 1
    return zbir

def iste_veze(maska_list, edges):
    iste = []
    for a, b in edges:
        if maska_list[a] == maska_list[b]:
            iste.append([a, b])
    return iste

def grane_rez(edges, iste):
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

def main():
    print("FULL ROOT KINGSTON FEZ REZ BFS VAGA")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("KINGSTON FEZ REZ BFS VAGA qp=1")
    pocetak_vrijeme = time.time()
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    grafovi = []
    for redni in range(len(zapis_graf["backendi"])):
        backend = zapis_graf["backendi"][redni]
        ime = "cip" + str(redni)
        for kljuc in ["ime", "backend", "name", "backend_name"]:
            if kljuc in backend:
                ime = str(backend[kljuc])
                break
        edges = []
        for e in backend["edges"]:
            a = e[0]
            b = e[1]
            if a > b:
                a, b = b, a
            edges.append((a, b))
        edges = sorted(set(edges))
        grafovi.append((ime, edges))
        print("cip", ime, "veza", len(edges))
    ime0, edges0 = grafovi[0]
    ime1, edges1 = grafovi[1]
    skup0 = set(edges0)
    skup1 = set(edges1)
    samo0 = sorted(skup0 - skup1)
    samo1 = sorted(skup1 - skup0)
    zajednicke = sorted(skup0 & skup1)
    print("SEGMENT KINGSTON FEZ zajednickih veza",
          len(zajednicke))
    print("SEGMENT KINGSTON FEZ samo", ime0, len(samo0), samo0)
    print("SEGMENT KINGSTON FEZ samo", ime1, len(samo1), samo1)
    print("SEGMENT KINGSTON FEZ grafovi isti",
          skup0 == skup1)
    bfs_zapisi = {}
    for ime, edges in grafovi:
        veze = veze_od_edges(edges)
        daljina, red = bfs(veze, CENTAR)
        najdalji = max(daljina.values())
        na_najdaljoj = []
        for v in range(N):
            if daljina[v] == najdalji:
                na_najdaljoj.append(v)
        stepen = {}
        for i in range(N):
            stepen[i] = len(veze[i])
        raspodjela = {}
        for i in range(N):
            s = stepen[i]
            if s not in raspodjela:
                raspodjela[s] = 0
            raspodjela[s] = raspodjela[s] + 1
        parnost0 = 0
        parnost1 = 0
        for v in range(N):
            if daljina[v] % 2 == 0:
                parnost0 = parnost0 + 1
            else:
                parnost1 = parnost1 + 1
        print("SEGMENT BFS", ime, "centar", CENTAR,
              "susjedi", sorted(veze[CENTAR]))
        print("SEGMENT BFS", ime, "najdalja udaljenost",
              najdalji, "kubiti", na_najdaljoj)
        print("SEGMENT BFS", ime, "red prvih 20", red[:20])
        print("SEGMENT BFS", ime, "red zadnjih 20", red[-20:])
        print("SEGMENT BFS", ime, "raspodjela stepena",
              raspodjela)
        print("SEGMENT VAGA BFS parnost", ime,
              "parna daljina", parnost0,
              "neparna daljina", parnost1)
        bfs_zapisi[ime] = {
            "susjedi_centra": sorted(veze[CENTAR]),
            "najdalja_udaljenost": najdalji,
            "najdalji_kubiti": na_najdaljoj,
            "red_prvih_20": red[:20],
            "red_zadnjih_20": red[-20:],
            "raspodjela_stepena": raspodjela,
            "parnost": [parnost0, parnost1]}
    with open("maska_master_172.json", encoding="utf-8") as f:
        master = json.load(f)
    maske = master["maske"]
    print("maski na vrhu iz mastera", len(maske))
    zapisi = []
    for zapis_maske in maske:
        broj = zapis_maske["broj"]
        maska_list = zapis_maske["maska"]
        nula = maska_list.count(0)
        jedan = maska_list.count(1)
        raz0 = razlicite(maska_list, edges0)
        raz1 = razlicite(maska_list, edges1)
        iste0 = iste_veze(maska_list, edges0)
        iste1 = iste_veze(maska_list, edges1)
        grane0 = grane_rez(edges0, iste0)
        grane1 = grane_rez(edges1, iste1)
        vaga_ok = nula == VAGA and jedan == VAGA
        print("SEGMENT VAGA maska", broj,
              "nula", nula, "jedan", jedan,
              "vaga 78 78", vaga_ok,
              "bit78", maska_list[CENTAR],
              "bit146", maska_list[146])
        print("SEGMENT REZ maska", broj, ime0,
              "razlicite", raz0, "istih", len(iste0), iste0,
              "grana", len(grane0),
              "velicine", [len(g) for g in grane0])
        print("SEGMENT REZ maska", broj, ime1,
              "razlicite", raz1, "istih", len(iste1), iste1,
              "grana", len(grane1),
              "velicine", [len(g) for g in grane1])
        zapisi.append({
            "broj": broj, "nula": nula, "jedan": jedan,
            "vaga_ok": vaga_ok,
            "razlicite_kingston": raz0,
            "razlicite_fez": raz1,
            "iste_kingston": iste0,
            "iste_fez": iste1,
            "grane_kingston": [len(g) for g in grane0],
            "grane_fez": [len(g) for g in grane1]})
    sve_vaga = True
    sve_172 = True
    for z in zapisi:
        if not z["vaga_ok"]:
            sve_vaga = False
        if z["razlicite_kingston"] != 172:
            sve_172 = False
        if z["razlicite_fez"] != 172:
            sve_172 = False
    print("SEGMENT VAGA sve maske vaga 78 78", sve_vaga)
    print("SEGMENT REZ sve maske 172 na oba cipa", sve_172)
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1,
             "cipovi": [ime0, ime1],
             "zajednickih_veza": len(zajednicke),
             "samo_prvi": samo0,
             "samo_drugi": samo1,
             "grafovi_isti": skup0 == skup1,
             "bfs": bfs_zapisi,
             "maske": zapisi,
             "sve_vaga_78_78": sve_vaga,
             "sve_172_oba_cipa": sve_172,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "kubit 146 po mjerenju tog dana",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("kingston_fez_rez_bfs_vaga.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno kingston_fez_rez_bfs_vaga.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()