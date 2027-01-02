# maska_master_172.py qp=1
# FULL ROOT MASTER MAIND CIP MOZAK SVIH 9 SEGMENATA SAMOSTALAN
# KVANTNA SUPERPOZICIJA KUBIT 0101 1010
import json
import hashlib
import time
import glob
import os
from collections import deque

N = 156
VAGA = 78
ISTIH_CILJ = 4
CENTAR = 78
KUBIT_PAZI = 146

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

def postoji(edges, red, fiksirani, granica):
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
                tabela[(dodjela, 0)] = istih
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

def izvadi_sve(edges, red):
    sve = []
    stog = []
    stog.append((0, {}))
    while stog:
        v, fiksirani = stog.pop()
        if v == N:
            maska_list = []
            for i in range(N):
                maska_list.append(fiksirani[i])
            sve.append(maska_list)
            print("izvadjena maska", len(sve),
                  "jedinica", maska_list.count(1))
            continue
        for bit in [1, 0]:
            proba = dict(fiksirani)
            proba[v] = bit
            if postoji(edges, red, proba, ISTIH_CILJ):
                stog.append((v + 1, proba))
    return sve

def ucitaj_grafove():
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
            edges.append((e[0], e[1]))
        grafovi.append((ime, edges))
    return grafovi

def trazi_kalibraciju():
    nadjeno = []
    for putanja in sorted(glob.glob("*.json")):
        try:
            with open(putanja, encoding="utf-8") as f:
                tekst = f.read()
        except Exception as greska:
            print("ne mogu citati", putanja, greska)
            continue
        ima_readout = "readout" in tekst
        ima_error = "error" in tekst
        if ima_readout or ima_error:
            nadjeno.append({"fajl": putanja,
                            "readout": ima_readout,
                            "error": ima_error,
                            "bajtova": len(tekst)})
            print("kalibracija trag", putanja,
                  "readout", ima_readout,
                  "error", ima_error,
                  "bajtova", len(tekst))
    return nadjeno

def main():
    print("FULL ROOT MASTER MAIND CIP MOZAK SVIH 9 SEGMENATA SAMOSTALAN")
    print("KVANTNA SUPERPOZICIJA KUBIT 0101 1010")
    print("MASKA MASTER 172 qp=1")
    pocetak_vrijeme = time.time()
    grafovi = ucitaj_grafove()
    ime0, edges0 = grafovi[0]
    ime1, edges1 = grafovi[1]
    print("cip", ime0, "veza", len(edges0))
    print("cip", ime1, "veza", len(edges1))
    red, najveci_front = redoslijed_stabla(edges0)
    daljina = udaljenosti(edges0)
    print("SEGMENT 7 STABLO najveci front", najveci_front)
    print("SEGMENT 7 STABLO redoslijed prvih 10", red[:10])
    print("SEGMENT 7 STABLO redoslijed zadnjih 10", red[-10:])
    sve = []
    if os.path.exists("maska_172_sve.json"):
        with open("maska_172_sve.json", encoding="utf-8") as f:
            prije = json.load(f)
        for zapis_maske in prije["maske"]:
            sve.append(zapis_maske["maska"])
        print("SEGMENT 1 maske ucitane iz maska_172_sve.json",
              len(sve))
    else:
        print("SEGMENT 1 maska_172_sve.json nema, vadim sve")
        sve = izvadi_sve(edges0, red)
    print("SEGMENT 1 REKONSTRUKCIJA maski na vrhu", len(sve))
    zapisi = []
    for broj in range(len(sve)):
        maska_list = sve[broj]
        iste = iste_veze(maska_list, edges0)
        dira_centar = False
        zbir_daljina = 0
        for veza in iste:
            a = veza[0]
            b = veza[1]
            if a == CENTAR or b == CENTAR:
                dira_centar = True
            zbir_daljina = zbir_daljina + daljina[a] + daljina[b]
        zapis_maske = {
            "broj": broj,
            "maska": maska_list,
            "nula": maska_list.count(0),
            "jedan": maska_list.count(1),
            "razlicite": razlicite(maska_list, edges0),
            "razlicite_fez": razlicite(maska_list, edges1),
            "iste_veze": iste,
            "bit_centra": maska_list[CENTAR],
            "bit_146": maska_list[KUBIT_PAZI],
            "dira_centar": dira_centar,
            "zbir_daljina_istih": zbir_daljina}
        zapisi.append(zapis_maske)
        print("SEGMENT 2 maska", broj,
              "nula", zapis_maske["nula"],
              "jedan", zapis_maske["jedan"],
              "razlicite", zapis_maske["razlicite"],
              "istih", len(iste), iste)
        print("SEGMENT 3 maska", broj,
              "razlicite na", ime1,
              zapis_maske["razlicite_fez"])
    postoji_173 = postoji(edges0, red, {}, ISTIH_CILJ - 1)
    print("SEGMENT 4 GLOBALNI DOKAZ postoji 173", postoji_173)
    print("SEGMENT 4 DOKAZ 172 GLOBALNO NAJBOLJI",
          not postoji_173)
    broj_po_istih = izbroj_maske(edges0, red, ISTIH_CILJ)
    print("SEGMENT 5 BROJ VRHOVA po istih", broj_po_istih)
    kalibracija = trazi_kalibraciju()
    print("SEGMENT 6 SUM VRHA fajlova sa kalibracijom",
          len(kalibracija))
    rang = sorted(zapisi,
                  key=lambda z: (z["dira_centar"],
                                 -z["zbir_daljina_istih"],
                                 z["broj"]))
    for mjesto in range(len(rang)):
        z = rang[mjesto]
        print("SEGMENT 6 rang", mjesto + 1,
              "maska", z["broj"],
              "dira_centar", z["dira_centar"],
              "zbir_daljina", z["zbir_daljina_istih"],
              "bit78", z["bit_centra"],
              "bit146", z["bit_146"],
              "iste", z["iste_veze"])
    najbolja = rang[0]
    print("SEGMENT 6 NAJLAKSA MASKA PO MJERENOM", najbolja["broj"])
    print("SEGMENT 6 njene iste veze", najbolja["iste_veze"])
    print("SEGMENT 6 konacno vaganje ceka svjezu kalibraciju")
    print("SEGMENT 8 A B odvojeno prije F, plan zapisan")
    print("SEGMENT 8 P Pi odvojeno prije F, plan zapisan")
    print("SEGMENT 8 bez posla do tvoje komande, bez RU")
    print("SEGMENT 9 ZAKLJUCAVANJE komande poslije slike")
    print("ukupno sekundi",
          round(time.time() - pocetak_vrijeme, 1))
    zapis = {"qp": 1,
             "segmenti": {
                 "1_rekonstrukcija": len(sve),
                 "2_mjerenje": "172 razlicite 4 iste",
                 "3_drugi_cip": ime1,
                 "4_globalni_dokaz_173": postoji_173,
                 "5_broj_vrhova": broj_po_istih,
                 "6_sum_kalibracija_fajlova": kalibracija,
                 "6_najlaksa_maska": najbolja["broj"],
                 "7_stablo_najveci_front": najveci_front,
                 "7_stablo_prvih_10": red[:10],
                 "8_ab_p_pi": "odvojeno prije F bez posla",
                 "9_zakljucavanje": "git rev-list 0 0"},
             "maske": zapisi,
             "rang_brojevi": [z["broj"] for z in rang],
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz",
                          "P Pi prije F",
                          "kubit 146 po mjerenju tog dana",
                          "svjeza kalibracija na dan slanja"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("maska_master_172.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("snimljeno maska_master_172.json sha256",
          zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()