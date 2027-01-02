# maska_provjera_167.py qp=1
# FULL ROOT MASTER MAIND U KVANTNOM KUBITU 0101 1010
import json
import hashlib
import random
import time

N = 156
SJEME = 418
POTRESANJA = 418
JACINE = [2, 3, 4, 5, 8, 13]
MAX_KRUGOVA = 418
KANDIDATA = 24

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

def penji_masku(maska_list, edges, veze):
    krug = 0
    while krug < MAX_KRUGOVA:
        krug = krug + 1
        raz_prije = razlicite(maska_list, edges)
        delte = []
        for q in range(N):
            delte.append(delta_okret(maska_list, q, veze))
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
            return maska_list
        maska_list = postavi(maska_list, najbolji_q0, 1)
        maska_list = postavi(maska_list, najbolji_q1, 0)
    print("STOP granica krugova", MAX_KRUGOVA)
    return maska_list

def main():
    print("FULL ROOT MASTER MAIND U KVANTNOM KUBITU 0101 1010")
    print("MASKA PROVJERA 167 qp=1")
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
    with open("maska_provjera_166.json", encoding="utf-8") as f:
        prije = json.load(f)
    print("iz fajla provjera razlicite",
          prije["provjera_razlicite"],
          "zamjena boljih", prije["zamjena_boljih"],
          "zamjena jednakih", prije["zamjena_jednakih"],
          "lokalni vrh", prije["lokalni_vrh"])
    print("iz fajla vrh razlicite", prije["vrh_razlicite"])
    maska_list = list(prije["maska"])
    print("maska iz fajla duzina", len(maska_list),
          "nula", maska_list.count(0),
          "jedan", maska_list.count(1))
    raz0 = razlicite(maska_list, edges)
    print("razlicite izmjereno", raz0,
          "u fajlu", prije["vrh_razlicite"],
          "jednaki", raz0 == prije["vrh_razlicite"])
    nule = []
    jedinice = []
    for q in range(N):
        if maska_list[q] == 0:
            nule.append(q)
        else:
            jedinice.append(q)
    print("parova za provjeru", len(nule) * len(jedinice))
    boljih = 0
    jednakih = 0
    najbolji_raz = raz0
    najbolji_q0 = -1
    najbolji_q1 = -1
    for q0 in nule:
        for q1 in jedinice:
            maska_list = postavi(maska_list, q0, 1)
            maska_list = postavi(maska_list, q1, 0)
            raz = razlicite(maska_list, edges)
            maska_list = postavi(maska_list, q0, 0)
            maska_list = postavi(maska_list, q1, 1)
            if raz > raz0:
                boljih = boljih + 1
            if raz == raz0:
                jednakih = jednakih + 1
            if raz > najbolji_raz:
                najbolji_raz = raz
                najbolji_q0 = q0
                najbolji_q1 = q1
    print("zamjena boljih od", raz0, "ima", boljih)
    print("zamjena jednakih", raz0, "ima", jednakih)
    print("najbolja zamjena razlicite", najbolji_raz,
          "q0", najbolji_q0, "q1", najbolji_q1)
    print("lokalni vrh potvrdjen", boljih == 0)
    print("sekundi provjera",
          round(time.time() - pocetak_vrijeme, 1))
    print("POTRESANJA sjeme", SJEME,
          "potresanja", POTRESANJA,
          "jacine", JACINE,
          "kandidata", KANDIDATA)
    rng = random.Random(SJEME)
    najbolja_maska = list(maska_list)
    vrh = raz0
    raspodjela = {}
    po_jacini = {}
    for potres in range(1, POTRESANJA + 1):
        jacina = JACINE[(potres - 1) % len(JACINE)]
        nova = list(maska_list)
        for korak in range(jacina):
            nule2 = []
            jedinice2 = []
            for q in range(N):
                if nova[q] == 0:
                    nule2.append(q)
                else:
                    jedinice2.append(q)
            q0 = rng.choice(nule2)
            q1 = rng.choice(jedinice2)
            nova = postavi(nova, q0, 1)
            nova = postavi(nova, q1, 0)
        assert nova.count(0) == 78
        assert nova.count(1) == 78
        nova = penji_masku(nova, edges, veze)
        raz = razlicite(nova, edges)
        if raz in raspodjela:
            raspodjela[raz] = raspodjela[raz] + 1
        else:
            raspodjela[raz] = 1
        if jacina not in po_jacini:
            po_jacini[jacina] = raz
        if raz > po_jacini[jacina]:
            po_jacini[jacina] = raz
        if raz > vrh:
            vrh = raz
            najbolja_maska = list(nova)
            print("potres", potres, "jacina", jacina,
                  "novi vrh razlicite", raz,
                  "sekundi",
                  round(time.time() - pocetak_vrijeme, 1))
        if potres % 10 == 0:
            print("uradjeno potresanja", potres,
                  "vrh", vrh,
                  "sekundi",
                  round(time.time() - pocetak_vrijeme, 1))
    print("potresanja ukupno", POTRESANJA)
    print("raspodjela vrhova", dict(sorted(raspodjela.items())))
    print("najbolji po jacini", dict(sorted(po_jacini.items())))
    print("vrh razlicite", vrh)
    print("prelazi 167", vrh > 167)
    print("jednaki 167", vrh == 167)
    print("do svih 176 fali", 176 - vrh)
    print("nula", najbolja_maska.count(0),
          "jedan", najbolja_maska.count(1))
    print("maska", "".join(str(x) for x in najbolja_maska))
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1, "sjeme": SJEME,
             "provjera_razlicite": raz0,
             "zamjena_boljih": boljih,
             "zamjena_jednakih": jednakih,
             "lokalni_vrh": boljih == 0,
             "potresanja": POTRESANJA,
             "jacine": JACINE,
             "raspodjela": {str(k): v
                            for k, v in raspodjela.items()},
             "po_jacini": {str(k): v
                           for k, v in po_jacini.items()},
             "vrh_razlicite": vrh,
             "maska": najbolja_maska,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("maska_provjera_167.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno maska_provjera_167.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()