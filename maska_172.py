# maska_172.py qp=1
# FULL ROOT MASTER MAIND CIP MOZAK SVI SEGMENTI
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
from collections import deque

N = 156
VAGA = 78
ISTIH_CILJ = 4
CENTAR = 78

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

def udaljenosti(edges):
    veze = {}
    for i in range(N):
        veze[i] = []
    for a, b in edges:
        veze[a].append(b)
        veze[b].append(a)
    daljina = {}
    daljina[CENTAR] = 0
    red_cek = deque()
    red_cek.append(CENTAR)
    while red_cek:
        v = red_cek.popleft()
        for u in veze[v]:
            if u not in daljina:
                daljina[u] = daljina[v] + 1
                red_cek.append(u)
    return daljina

def redoslijed_stabla(edges):
    veze = {}
    for i in range(N):
        veze[i] = set()
    for a, b in edges:
        veze[a].add(b)
        veze[b].add(a)
    preostali = set(range(N))
    red = []
    najveci_front = 0
    while preostali:
        najbolji = -1
        najbolji_kljuc = None
        for v in preostali:
            susjedi = [u for u in veze[v] if u in preostali]
            punjenje = 0
            for i in range(len(susjedi)):
                for j in range(i + 1, len(susjedi)):
                    if susjedi[j] not in veze[susjedi[i]]:
                        punjenje = punjenje + 1
            kljuc = (punjenje, len(susjedi), v)
            if najbolji_kljuc is None or kljuc < najbolji_kljuc:
                najbolji_kljuc = kljuc
                najbolji = v
        susjedi = [u for u in veze[najbolji] if u in preostali]
        if len(susjedi) > najveci_front:
            najveci_front = len(susjedi)
        for i in range(len(susjedi)):
            for j in range(i + 1, len(susjedi)):
                veze[susjedi[i]].add(susjedi[j])
                veze[susjedi[j]].add(susjedi[i])
        red.append(najbolji)
        preostali.remove(najbolji)
    return red, najveci_front

def spoji_faktore(faktori, opseg, granica):
    pozicija = {}
    for i in range(len(opseg)):
        pozicija[opseg[i]] = i
    tabela = {}
    ukupno = 1 << len(opseg)
    for dodjela in range(ukupno):
        dp = {}
        dp[0] = 0
        for faktor in faktori:
            f_opseg = faktor[0]
            f_tabela = faktor[1]
            f_dodjela = 0
            for i in range(len(f_opseg)):
                bit = (dodjela >> pozicija[f_opseg[i]]) & 1
                if bit:
                    f_dodjela = f_dodjela | (1 << i)
            novi_dp = {}
            for broj1, istih1 in dp.items():
                for kljuc, istih2 in f_tabela.items():
                    if kljuc[0] != f_dodjela:
                        continue
                    broj = broj1 + kljuc[1]
                    if broj > VAGA:
                        continue
                    istih = istih1 + istih2
                    if istih > granica:
                        continue
                    if broj not in novi_dp:
                        novi_dp[broj] = istih
                    elif istih < novi_dp[broj]:
                        novi_dp[broj] = istih
            dp = novi_dp
            if not dp:
                break
        for broj, istih in dp.items():
            tabela[(dodjela, broj)] = istih
    return tabela

def kante_pocetne(edges, mjesto, granica):
    kante = {}
    for v in range(N):
        kante[v] = []
    for a, b in edges:
        opseg = (a, b)
        tabela = {}
        for dodjela in range(4):
            bit_a = dodjela & 1
            bit_b = (dodjela >> 1) & 1
            istih = 1 if bit_a == bit_b else 0
            if istih <= granica:
                tabela[(dodjela, 0)] = istih
        prvi = a if mjesto[a] < mjesto[b] else b
        kante[prvi].append((opseg, tabela))
    return kante

def postoji(edges, red, fiksirani, granica):
    mjesto = {}
    for i in range(N):
        mjesto[red[i]] = i
    kante = kante_pocetne(edges, mjesto, granica)
    zavrsni = None
    for korak in range(N):
        v = red[korak]
        faktori = kante[v]
        opseg_set = set()
        opseg_set.add(v)
        for faktor in faktori:
            for u in faktor[0]:
                opseg_set.add(u)
        opseg = sorted(opseg_set, key=lambda u: mjesto[u])
        tabela = spoji_faktore(faktori, opseg, granica)
        poz_v = opseg.index(v)
        novi_opseg = []
        for u in opseg:
            if u != v:
                novi_opseg.append(u)
        nova_tabela = {}
        for kljuc, istih in tabela.items():
            dodjela = kljuc[0]
            broj = kljuc[1]
            bit_v = (dodjela >> poz_v) & 1
            if v in fiksirani and bit_v != fiksirani[v]:
                continue
            novi_broj = broj + bit_v
            if novi_broj > VAGA:
                continue
            nova_dodjela = 0
            for i in range(len(novi_opseg)):
                u = novi_opseg[i]
                bit = (dodjela >> opseg.index(u)) & 1
                if bit:
                    nova_dodjela = nova_dodjela | (1 << i)
            novi_kljuc = (nova_dodjela, novi_broj)
            if novi_kljuc not in nova_tabela:
                nova_tabela[novi_kljuc] = istih
            elif istih < nova_tabela[novi_kljuc]:
                nova_tabela[novi_kljuc] = istih
        if not nova_tabela:
            return False
        if not novi_opseg:
            zavrsni = nova_tabela
        else:
            sljedeci = novi_opseg[0]
            kante[sljedeci].append((tuple(novi_opseg),
                                    nova_tabela))
    if zavrsni is None:
        return False
    for kljuc, istih in zavrsni.items():
        if kljuc[1] == VAGA:
            return True
    return False

def spoji_brojanje(faktori, opseg, granica):
    pozicija = {}
    for i in range(len(opseg)):
        pozicija[opseg[i]] = i
    tabela = {}
    ukupno = 1 << len(opseg)
    for dodjela in range(ukupno):
        dp = {}
        dp[(0, 0)] = 1
        for faktor in faktori:
            f_opseg = faktor[0]
            f_tabela = faktor[1]
            f_dodjela = 0
            for i in range(len(f_opseg)):
                bit = (dodjela >> pozicija[f_opseg[i]]) & 1
                if bit:
                    f_dodjela = f_dodjela | (1 << i)
            novi_dp = {}
            for kljuc1, broj_maski1 in dp.items():
                for kljuc2, broj_maski2 in f_tabela.items():
                    if kljuc2[0] != f_dodjela:
                        continue
                    broj = kljuc1[0] + kljuc2[1]
                    if broj > VAGA:
                        continue
                    istih = kljuc1[1] + kljuc2[2]
                    if istih > granica:
                        continue
                    novi_kljuc = (broj, istih)
                    zbir = broj_maski1 * broj_maski2
                    if novi_kljuc not in novi_dp:
                        novi_dp[novi_kljuc] = zbir
                    else:
                        novi_dp[novi_kljuc] = novi_dp[novi_kljuc] + zbir
            dp = novi_dp
            if not dp:
                break
        for kljuc, broj_maski in dp.items():
            tabela[(dodjela, kljuc[0], kljuc[1])] = broj_maski
    return tabela

def izbroj_maske(edges, red, granica):
    mjesto = {}
    for i in range(N):
        mjesto[red[i]] = i
    kante = {}
    for v in range(N):
        kante[v] = []
    for a, b in edges:
        opseg = (a, b)
        tabela = {}
        for dodjela in range(4):
            bit_a = dodjela & 1
            bit_b = (dodjela >> 1) & 1
            istih = 1 if bit_a == bit_b else 0
            if istih <= granica:
                tabela[(dodjela, 0, istih)] = 1
        prvi = a if mjesto[a] < mjesto[b] else b
        kante[prvi].append((opseg, tabela))
    zavrsni = None
    for korak in range(N):
        v = red[korak]
        faktori = kante[v]
        opseg_set = set()
        opseg_set.add(v)
        for faktor in faktori:
            for u in faktor[0]:
                opseg_set.add(u)
        opseg = sorted(opseg_set, key=lambda u: mjesto[u])
        tabela = spoji_brojanje(faktori, opseg, granica)
        poz_v = opseg.index(v)
        novi_opseg = []
        for u in opseg:
            if u != v:
                novi_opseg.append(u)
        nova_tabela = {}
        for kljuc, broj_maski in tabela.items():
            dodjela = kljuc[0]
            broj = kljuc[1]
            istih = kljuc[2]
            bit_v = (dodjela >> poz_v) & 1
            novi_broj = broj + bit_v
            if novi_broj > VAGA:
                continue
            nova_dodjela = 0
            for i in range(len(novi_opseg)):
                u = novi_opseg[i]
                bit = (dodjela >> opseg.index(u)) & 1
                if bit:
                    nova_dodjela = nova_dodjela | (1 << i)
            novi_kljuc = (nova_dodjela, novi_broj, istih)
            if novi_kljuc not in nova_tabela:
                nova_tabela[novi_kljuc] = broj_maski
            else:
                nova_tabela[novi_kljuc] = nova_tabela[novi_kljuc] + broj_maski
        if not novi_opseg:
            zavrsni = nova_tabela
        else:
            sljedeci = novi_opseg[0]
            kante[sljedeci].append((tuple(novi_opseg),
                                    nova_tabela))
    broj_po_istih = {}
    if zavrsni is not None:
        for kljuc, broj_maski in zavrsni.items():
            if kljuc[1] == VAGA:
                broj_po_istih[kljuc[2]] = broj_maski
    return broj_po_istih

def main():
    print("FULL ROOT MASTER MAIND CIP MOZAK SVI SEGMENTI")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("MASKA 172 NADOGRADJENA qp=1")
    pocetak_vrijeme = time.time()
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    backendi = zapis_graf["backendi"]
    grafovi = []
    for redni in range(len(backendi)):
        backend = backendi[redni]
        ime = "cip" + str(redni)
        for kljuc in ["ime", "backend", "name", "backend_name"]:
            if kljuc in backend:
                ime = str(backend[kljuc])
                break
        edges = []
        for e in backend["edges"]:
            edges.append((e[0], e[1]))
        grafovi.append((ime, edges))
        print("cip", ime, "veza", len(edges))
    ime0, edges0 = grafovi[0]
    red, najveci_front = redoslijed_stabla(edges0)
    print("SEGMENT STABLO redoslijed prvih 10", red[:10])
    print("SEGMENT STABLO najveci front", najveci_front)
    print("cilj istih najvise", ISTIH_CILJ,
          "razlicite najmanje", len(edges0) - ISTIH_CILJ)
    print("SEGMENT 1 postoji 172 bez fiksiranja",
          postoji(edges0, red, {}, ISTIH_CILJ))
    fiksirani = {}
    for v in range(N):
        proba = dict(fiksirani)
        proba[v] = 0
        if postoji(edges0, red, proba, ISTIH_CILJ):
            fiksirani[v] = 0
        else:
            fiksirani[v] = 1
        if (v + 1) % 10 == 0 or v == N - 1:
            print("fiksirano kubita", v + 1, "od", N,
                  "jedinica do sada",
                  sum(fiksirani.values()),
                  "sekundi",
                  round(time.time() - pocetak_vrijeme, 1))
    maska_list = []
    for v in range(N):
        maska_list.append(fiksirani[v])
    print("SEGMENT 1 maska duzina", len(maska_list),
          "nula", maska_list.count(0),
          "jedan", maska_list.count(1))
    print("SEGMENT 1 bit centra", CENTAR, maska_list[CENTAR])
    rezultati_cip = []
    for ime, edges in grafovi:
        raz = razlicite(maska_list, edges)
        iste = iste_veze(maska_list, edges)
        print("SEGMENT 2", ime, "razlicite", raz,
              "istih", len(edges) - raz)
        print("SEGMENT 2", ime, "iste veze", iste)
        rezultati_cip.append({"ime": ime, "razlicite": raz,
                              "istih": len(edges) - raz,
                              "iste_veze": iste})
    daljina = udaljenosti(edges0)
    iste0 = iste_veze(maska_list, edges0)
    for veza in iste0:
        a = veza[0]
        b = veza[1]
        print("SEGMENT 5 ista veza", veza,
              "bit", maska_list[a],
              "udaljenost od centra", daljina[a], daljina[b])
    postoji_173 = postoji(edges0, red, {}, ISTIH_CILJ - 1)
    print("SEGMENT 3 postoji 173 istih najvise",
          ISTIH_CILJ - 1, postoji_173)
    print("SEGMENT 3 DOKAZ 172 GLOBALNO NAJBOLJI",
          not postoji_173)
    broj_po_istih = izbroj_maske(edges0, red, ISTIH_CILJ)
    print("SEGMENT 4 broj maski po istih", broj_po_istih)
    broj_vrhova = 0
    if ISTIH_CILJ in broj_po_istih:
        broj_vrhova = broj_po_istih[ISTIH_CILJ]
    print("SEGMENT 4 maski na vrhu istih", ISTIH_CILJ,
          broj_vrhova)
    print("maska", "".join(str(v) for v in maska_list))
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "istih_cilj": ISTIH_CILJ,
             "maska": maska_list,
             "nula": maska_list.count(0),
             "jedan": maska_list.count(1),
             "bit_centra": maska_list[CENTAR],
             "cipovi": rezultati_cip,
             "postoji_173": postoji_173,
             "dokaz_172_globalno_najbolji": not postoji_173,
             "broj_maski_po_istih": broj_po_istih,
             "broj_maski_na_vrhu": broj_vrhova,
             "najveci_front": najveci_front,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "kubit 146 po mjerenju tog dana",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("maska_172.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT 6 snimljeno maska_172.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()