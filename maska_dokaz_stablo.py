# maska_dokaz_stablo.py qp=1
# FULL ROOT KORJEN STABLO GRANE SVA KOLA
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time

N = 156
VAGA = 78
ISTIH_NAJVISE = 7

def razlicite(maska_list, edges):
    zbir = 0
    for a, b in edges:
        if maska_list[a] != maska_list[b]:
            zbir = zbir + 1
    return zbir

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

def spoji_faktore(faktori, opseg):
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
                    if istih > ISTIH_NAJVISE:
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

def dokazi(ime, edges, trag):
    print("KORJEN CIP", ime, "kubita", N, "veza", len(edges))
    print("maska trag razlicite", razlicite(trag, edges),
          "istih", len(edges) - razlicite(trag, edges))
    red, najveci_front = redoslijed_stabla(edges)
    print("STABLO redoslijed prvih 10", red[:10])
    print("GRANE najveci front po stablu", najveci_front)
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
            if istih <= ISTIH_NAJVISE:
                tabela[(dodjela, 0)] = istih
        prvi = a if mjesto[a] < mjesto[b] else b
        kante[prvi].append((opseg, tabela))
    pocetak = time.time()
    najveci_opseg = 0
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
        if len(opseg) > najveci_opseg:
            najveci_opseg = len(opseg)
        tabela = spoji_faktore(faktori, opseg)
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
        if korak % 10 == 0 or korak == N - 1:
            print("korak", korak + 1, "od", N,
                  "kubit", v,
                  "opseg", len(opseg),
                  "stanja", len(nova_tabela),
                  "sekundi", round(time.time() - pocetak, 1))
        if not novi_opseg:
            zavrsni = nova_tabela
        else:
            sljedeci = novi_opseg[0]
            kante[sljedeci].append((tuple(novi_opseg),
                                    nova_tabela))
    print(ime, "SVA KOLA izbrojana, veza", len(edges))
    print(ime, "najveci opseg grane", najveci_opseg)
    postoji_bolja = False
    najmanje_istih = None
    if zavrsni is not None:
        for kljuc, istih in zavrsni.items():
            if kljuc[1] == VAGA:
                postoji_bolja = True
                najmanje_istih = istih
    print(ime, "postoji maska vaga 78 78 sa najvise",
          ISTIH_NAJVISE, "istih", postoji_bolja)
    print(ime, "najmanje istih u zavrsnom stanju",
          najmanje_istih)
    dokaz = not postoji_bolja
    print(ime, "DOKAZ 169 NE POSTOJI", dokaz)
    return {"ime": ime, "veza": len(edges),
            "najveci_front": najveci_front,
            "najveci_opseg": najveci_opseg,
            "postoji_169": postoji_bolja,
            "dokaz_169_ne_postoji": dokaz}

def main():
    print("FULL ROOT KORJEN STABLO GRANE SVA KOLA")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("MASKA DOKAZ STABLO qp=1")
    pocetak_vrijeme = time.time()
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    with open("maska_provjera_168.json", encoding="utf-8") as f:
        prije = json.load(f)
    trag = list(prije["maska"])
    assert len(trag) == N
    assert trag.count(0) == VAGA
    assert trag.count(1) == VAGA
    print("trag maska nula", trag.count(0),
          "jedan", trag.count(1))
    rezultati = []
    backendi = zapis_graf["backendi"]
    print("cipova u fajlu", len(backendi))
    for redni in range(len(backendi)):
        backend = backendi[redni]
        print("backend", redni, "kljucevi",
              sorted(backend.keys()))
        ime = "cip" + str(redni)
        for kljuc in ["ime", "backend", "name", "backend_name"]:
            if kljuc in backend:
                ime = str(backend[kljuc])
                break
        edges = []
        for e in backend["edges"]:
            edges.append((e[0], e[1]))
        rezultat = dokazi(ime, edges, trag)
        rezultati.append(rezultat)
        zapis = {"qp": 1, "rezultati": rezultati,
                 "fali_jos": ["USB ili drugi disk",
                              "RU dolazak", "A B dokaz"]}
        tekst = json.dumps(zapis, ensure_ascii=False,
                           sort_keys=True)
        zapis["sha256"] = hashlib.sha256(
            tekst.encode("utf-8")).hexdigest()
        with open("maska_dokaz_stablo.json", "w",
                  encoding="utf-8") as f:
            json.dump(zapis, f, ensure_ascii=False,
                      indent=1, sort_keys=True)
        print("snimljeno maska_dokaz_stablo.json sha256",
              zapis["sha256"])
        print("sekundi do sada",
              round(time.time() - pocetak_vrijeme, 1))
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()