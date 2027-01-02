# plod_13_komande.py qp=1
# FULL ROOT PLOD 13 KOMANDE OD JAKOG KUBITA PREMA GRLU
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
from collections import deque

N = 156
CENTAR = 78
MASKA_BROJ = 13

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

def slojevi_bfs(veze, pocetak, dozvoljeni):
    daljina = {}
    daljina[pocetak] = 0
    red_cek = deque()
    red_cek.append(pocetak)
    while red_cek:
        v = red_cek.popleft()
        for u in sorted(veze[v]):
            if u in dozvoljeni and u not in daljina:
                daljina[u] = daljina[v] + 1
                red_cek.append(u)
    najdalje = max(daljina.values())
    slojevi = []
    for d in range(najdalje + 1):
        sloj = []
        for v in sorted(daljina.keys()):
            if daljina[v] == d:
                sloj.append(v)
        slojevi.append(sloj)
    return daljina, slojevi

def main():
    print("FULL ROOT PLOD 13 KOMANDE OD JAKOG KUBITA PREMA GRLU")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("PLOD 13 KOMANDE qp=1")
    pocetak_vrijeme = time.time()
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    backend = zapis_graf["backendi"][0]
    edges = []
    for e in backend["edges"]:
        edges.append((e[0], e[1]))
    print("cip veza", len(edges))
    with open("maska_master_172.json", encoding="utf-8") as f:
        master = json.load(f)
    maska_list = None
    for zapis_maske in master["maske"]:
        if zapis_maske["broj"] == MASKA_BROJ:
            maska_list = zapis_maske["maska"]
    print("maska", MASKA_BROJ, "duzina", len(maska_list),
          "nula", maska_list.count(0),
          "jedan", maska_list.count(1),
          "bit78", maska_list[CENTAR],
          "bit146", maska_list[146])
    with open("kola_grane_plod.json", encoding="utf-8") as f:
        plod = json.load(f)
    zapis_ploda = None
    for z in plod["maske_grane_kola"]:
        if z["broj"] == MASKA_BROJ:
            zapis_ploda = z
    iste = zapis_ploda["iste_veze"]
    print("iste veze grla", iste)
    print("plod_zbir", zapis_ploda["plod_zbir"],
          "grlo_zbir", zapis_ploda["grlo_readout_zbir"],
          "grlo_najgori", zapis_ploda["grlo_najgori_kubit"])
    veze = veze_bez_grla(edges, iste)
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
    print("grana", len(grane),
          "velicine", [len(g) for g in grane])
    kola_zapisi = []
    for redni in range(len(grane)):
        grana = grane[redni]
        kolo = zapis_ploda["kola"][redni]
        jak = kolo["jak_kubit"]
        nula = 0
        jedan = 0
        for v in grana:
            if maska_list[v] == 0:
                nula = nula + 1
            else:
                jedan = jedan + 1
        daljina, slojevi = slojevi_bfs(veze, jak, set(grana))
        print("SEGMENT KOLO", redni,
              "velicina", len(grana),
              "jak kubit", jak,
              "bit jakog", maska_list[jak],
              "readout jakog", kolo["readout_jakog"],
              "vaga grane nula", nula, "jedan", jedan,
              "dira centar", CENTAR in grana)
        for d in range(len(slojevi)):
            print("SEGMENT KOLO", redni,
                  "sloj", d,
                  "kubita", len(slojevi[d]),
                  slojevi[d])
        kola_zapisi.append({
            "kolo": redni, "velicina": len(grana),
            "jak_kubit": jak, "bit_jakog": maska_list[jak],
            "readout_jakog": kolo["readout_jakog"],
            "vaga_nula": nula, "vaga_jedan": jedan,
            "dira_centar": CENTAR in grana,
            "slojevi": slojevi})
    print("SEGMENT GRLO prelazak redom")
    for a, b in iste:
        print("grlo veza", [a, b],
              "bit", maska_list[a], maska_list[b],
              "grana od", a, "grana od", b)
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "maska_broj": MASKA_BROJ,
             "maska": maska_list,
             "iste_veze": iste,
             "kola": kola_zapisi,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "kubit 146 po mjerenju tog dana",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plod_13_komande.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno plod_13_komande.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()