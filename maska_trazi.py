# maska_trazi.py qp=1
# FULL ROOT MASTER MAIND U KVANTNOM KUBITU 0101 1010
import json
import hashlib
import random
import time

N = 156
SJEME = 418
POCETAKA = 418
MAX_KRUGOVA = 418
KANDIDATA = 12

def postavi(maska_list, q, vrijednost):
    maska_list.pop(q)
    maska_list.insert(q, vrijednost)
    return maska_list

def razlicite(maska_list, edges):
    zbir = 0
    for a, b in edges:
        if maska_list[a] != maska_list[b]:
            zbir = zbir + 1
    return zbir

def delta_okret(maska_list, q, veze):
    delta = 0
    for susjed in veze[q]:
        if maska_list[susjed] == maska_list[q]:
            delta = delta + 1
        else:
            delta = delta - 1
    return delta

def penji_masku(maska_list, edges, veze, pocetak):
    assert isinstance(maska_list, list)
    assert len(maska_list) == N
    krug = 0
    while krug < MAX_KRUGOVA:
        krug = krug + 1
        raz_prije = razlicite(maska_list, edges)
        delte = []
        for q in range(N):
            delte.append(delta_okret(maska_list, q, veze))
        if pocetak == 1 and krug == 1:
            tipovi = []
            for d in delte:
                tipovi.append(type(d).__name__)
            print("provjera delte tipovi", sorted(set(tipovi)),
                  "prvih 10 delti", delte[:10])
        for d in delte:
            assert isinstance(d, int)
        nule = []
        jedinice = []
        for q in range(N):
            if maska_list[q] == 0:
                nule.append(q)
            else:
                jedinice.append(q)
        nule.sort(key=lambda q: delte[q], reverse=True)
        jedinice.sort(key=lambda q: delte[q], reverse=True)
        najbolji_q0 = -1
        najbolji_q1 = -1
        najbolji_raz = raz_prije
        for q0 in nule[:KANDIDATA]:
            for q1 in jedinice[:KANDIDATA]:
                maska_list = postavi(maska_list, q0, 1)
                maska_list = postavi(maska_list, q1, 0)
                raz = razlicite(maska_list, edges)
                maska_list = postavi(maska_list, q0, 0)
                maska_list = postavi(maska_list, q1, 1)
                if raz > najbolji_raz:
                    najbolji_raz = raz
                    najbolji_q0 = q0
                    najbolji_q1 = q1
        if najbolji_q0 == -1:
            if pocetak <= 2:
                print("penjanje vrh pocetak", pocetak,
                      "krug", krug, "razlicite", raz_prije)
            return maska_list
        maska_list = postavi(maska_list, najbolji_q0, 1)
        maska_list = postavi(maska_list, najbolji_q1, 0)
        raz_poslije = razlicite(maska_list, edges)
        assert raz_poslije == najbolji_raz
        assert raz_poslije > raz_prije
        if pocetak <= 2:
            print("penjanje pocetak", pocetak, "krug", krug,
                  "zamjena", najbolji_q0, najbolji_q1,
                  "razlicite", raz_prije, "u", raz_poslije)
    print("STOP granica krugova", pocetak, MAX_KRUGOVA)
    return maska_list

def maska_0101():
    maska_list = []
    for i in range(N):
        maska_list.append(i % 2)
    return maska_list

def maska_1010():
    maska_list = []
    for i in range(N):
        maska_list.append(1 - i % 2)
    return maska_list

def main():
    print("FULL ROOT MASTER MAIND U KVANTNOM KUBITU 0101 1010")
    print("MASKA TRAZI FLASH qp=1")
    print("sjeme", SJEME, "pocetaka", POCETAKA)
    pocetak_vrijeme = time.time()
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    edges = []
    for e in zapis_graf["backendi"][0]["edges"]:
        edges.append((e[0], e[1]))
    print("edges", len(edges))
    veze = {}
    for i in range(N):
        veze[i] = set()
    for a, b in edges:
        veze[a].add(b)
        veze[b].add(a)
    with open("maska_najbolja.json", encoding="utf-8") as f:
        stara = json.load(f)
    print("stara maska razlicite", stara["veze_razlicite"])
    najbolji_raz = -1
    najbolja_maska = None
    for pocetak in [1, 2]:
        if pocetak == 1:
            maska_list = maska_0101()
            print("pocetak 1 maska 0101 razlicite prije",
                  razlicite(maska_list, edges))
        else:
            maska_list = maska_1010()
            print("pocetak 2 maska 1010 razlicite prije",
                  razlicite(maska_list, edges))
        assert maska_list.count(0) == 78
        assert maska_list.count(1) == 78
        maska_list = penji_masku(maska_list, edges, veze, pocetak)
        raz = razlicite(maska_list, edges)
        print("pocetak", pocetak, "vrh razlicite", raz)
        if raz > najbolji_raz:
            najbolji_raz = raz
            najbolja_maska = list(maska_list)
    rng = random.Random(SJEME)
    raspodjela = {}
    for pocetak in range(1, POCETAKA + 1):
        mjesta = list(range(N))
        rng.shuffle(mjesta)
        maska_list = []
        for i in range(N):
            maska_list.append(0)
        for q in mjesta[:78]:
            maska_list = postavi(maska_list, q, 1)
        assert maska_list.count(0) == 78
        assert maska_list.count(1) == 78
        if pocetak == 1:
            print("provjera prvi nasumicni tip",
                  type(maska_list).__name__,
                  "duzina", len(maska_list),
                  "nula", maska_list.count(0),
                  "jedan", maska_list.count(1),
                  "razlicite prije",
                  razlicite(maska_list, edges))
        maska_list = penji_masku(maska_list, edges, veze, 3)
        raz = razlicite(maska_list, edges)
        if raz in raspodjela:
            raspodjela[raz] = raspodjela[raz] + 1
        else:
            raspodjela[raz] = 1
        if raz > najbolji_raz:
            najbolji_raz = raz
            najbolja_maska = list(maska_list)
            print("nasumicni", pocetak, "novi vrh razlicite", raz,
                  "sekundi", round(time.time() - pocetak_vrijeme, 1))
        if pocetak % 10 == 0:
            print("uradjeno nasumicnih", pocetak,
                  "najbolji", najbolji_raz,
                  "sekundi", round(time.time() - pocetak_vrijeme, 1))
    print("nasumicnih ukupno", POCETAKA)
    print("raspodjela vrhova", dict(sorted(raspodjela.items())))
    print("najbolji razlicite", najbolji_raz)
    print("stara maska razlicite", stara["veze_razlicite"])
    print("prelazi staru", najbolji_raz > stara["veze_razlicite"])
    print("jednaka staroj", najbolji_raz == stara["veze_razlicite"])
    print("nula", najbolja_maska.count(0),
          "jedan", najbolja_maska.count(1))
    print("maska", "".join(str(x) for x in najbolja_maska))
    print("ukupno sekundi", round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "sjeme": SJEME, "pocetaka": POCETAKA,
             "raspodjela": {str(k): v
                            for k, v in raspodjela.items()},
             "najbolji_razlicite": najbolji_raz,
             "stara_razlicite": stara["veze_razlicite"],
             "maska": najbolja_maska,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("maska_trazi.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno maska_trazi.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()