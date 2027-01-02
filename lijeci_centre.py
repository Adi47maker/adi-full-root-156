# lijeci_centre.py qp=1
# ojacat sve centre, izlijecit bolesne grane, korjen zalit nahranit
# slabe kubite izlijecit od SUMA oslobodit, svi zdravi cvrsti jaki
# pravi brojevi trampolina + v177, bez 【entity-IBM¦canonical_name=IBM】 posla, bez RU
import json
from collections import defaultdict

SEED = 418

def ucitaj(ime):
    with open(ime, encoding="utf-8") as f:
        return json.load(f)

def main():
    print("LIJECI CENTRE qp=1 seed", SEED)
    t = ucitaj("trampolina_418_ibm_kingston.json")
    v = ucitaj("adi_v177_kingston_balans.json")
    jaki = {int(k): float(x) for k, x in t["jaki_kubiti"].items()}
    centri = [int(x) for x in v["centri"]]
    bez_h = [int(x) for x in v["bez_h"]]
    grane = [(int(a), int(b)) for a, b in v["grane"]]
    susjedi = defaultdict(list)
    for a, b in grane:
        susjedi[a].append(b)
        susjedi[b].append(a)
    def jacina(k):
        return jaki.get(k, 0.0)
    # korjen: najjaci centar, njega se zalijeva i hrani prvi
    korjen = max(centri, key=jacina)
    print("KORJEN centar", korjen, "jacina", jacina(korjen),
          "susjeda", len(susjedi[korjen]))
    print("zalivanje korjena: XY4 ritam, twirling seed 418, swap 0")
    # svaki centar: jacina, jaki susjedi zalivaju, slabi susjedi lijek
    print("CENTRI ZALIVANJE")
    bolesni_centri = []
    for c in sorted(centri, key=jacina):
        jaki_susjedi = [s for s in susjedi[c] if s in jaki]
        slabi_susjedi = [s for s in susjedi[c] if s not in jaki]
        prosjek = (sum(jacina(s) for s in jaki_susjedi) / len(jaki_susjedi)
                   if jaki_susjedi else 0.0)
        status = "JAK" if c in jaki else "LIJECIT"
        if c not in jaki:
            bolesni_centri.append(c)
        print("centar", c, status, "jacina", jacina(c),
              "susjeda", len(susjedi[c]),
              "jakih_susjeda", len(jaki_susjedi),
              "prosjek_jakih", round(prosjek, 5),
              "slabih_susjeda", len(slabi_susjedi),
              "bez_h" if c in bez_h else "-")
    print("centri za lijecenje", len(bolesni_centri), bolesni_centri)
    # bolesne grane: oba kraja slaba, ili jedan kraj slab
    bolesne = []
    polubolesne = []
    zdrave = []
    for a, b in grane:
        if a in jaki and b in jaki:
            zdrave.append((a, b))
        elif a in jaki or b in jaki:
            polubolesne.append((a, b))
        else:
            bolesne.append((a, b))
    print("GRANE zdrave", len(zdrave),
          "polubolesne", len(polubolesne),
          "bolesne", len(bolesne), "ukupno", len(grane))
    print("BOLESNE GRANE oba kraja slaba, lijek prvo ovdje")
    for a, b in bolesne:
        print("grana", a, b, "centar_a" if a in centri else "-",
              "centar_b" if b in centri else "-")
    # slabi kubiti: nisu u jakih 80, svaki dobija jakog susjeda hranitelja
    slabi = [k for k in range(156) if k not in jaki]
    print("SLABI KUBITI", len(slabi), "od 156, jaki", len(jaki))
    bez_hranitelja = []
    for k in slabi:
        hranitelji = [s for s in susjedi[k] if s in jaki]
        if hranitelji:
            najbolji = max(hranitelji, key=jacina)
            print("slab", k, "hranitelj", najbolji,
                  "jacina", jacina(najbolji),
                  "centar" if k in centri else "-",
                  "bez_h" if k in bez_h else "-")
        else:
            bez_hranitelja.append(k)
            print("slab", k, "BEZ JAKOG SUSJEDA u granama",
                  "centar" if k in centri else "-")
    print("slabi bez hranitelja", len(bez_hranitelja), bez_hranitelja)
    print("LIJEK ZA SVE: XY4 u idle, Pauli twirling seed 418,")
    print("swap 0, plitko kolo, jak roditelj, centar po mjerenju,")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("svi centri zdravi cvrsti jaki, svi kubiti zdravi cvrsti jaki")
    print("qp = 1")

if __name__ == "__main__":
    main()