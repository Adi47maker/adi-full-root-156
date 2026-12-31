# roditelj_pravi.py qp=1
# pravi brojevi iz trampoline i v177, bez 【entity-IBM¦canonical_name=IBM】 posla, bez RU
import json

SEED = 418

def ucitaj(ime):
    with open(ime, encoding="utf-8") as f:
        return json.load(f)

def main():
    print("RODITELJ PRAVI qp=1 seed", SEED)
    t = ucitaj("trampolina_418_ibm_kingston.json")
    v = ucitaj("adi_v177_kingston_balans.json")
    jaki = {int(k): float(x) for k, x in t["jaki_kubiti"].items()}
    centri = [int(x) for x in v["centri"]]
    bez_h = [int(x) for x in v["bez_h"]]
    print("jaki kubiti", len(jaki), "broj_jakih", t["broj_jakih"],
          "balans", t["balans"])
    print("v177 balans", v["balans"],
          "balans_superpozicije", v["balans_superpozicije"],
          "cip", v["cip"])
    print("centri", len(centri), "bez_h", len(bez_h),
          "grane", len(v["grane"]))
    print("prva grana", str(v["grane"][0])[:200])
    # najjaci jaki kubiti uopste
    rang_jaki = sorted(jaki.items(), key=lambda x: -x[1])
    print("NAJJACI 10")
    for kubit, jacina in rang_jaki[:10]:
        print("kubit", kubit, "jacina", jacina,
              "centar" if kubit in centri else "-",
              "bez_h" if kubit in bez_h else "-")
    print("NAJSLABIJI JAKI 10")
    for kubit, jacina in rang_jaki[-10:]:
        print("kubit", kubit, "jacina", jacina,
              "centar" if kubit in centri else "-",
              "bez_h" if kubit in bez_h else "-")
    # centri rangirani po jacini, roditelj mora biti jak
    centri_jaki = [(k, jaki[k]) for k in centri if k in jaki]
    centri_slabi = [k for k in centri if k not in jaki]
    print("CENTRI JAKI", len(centri_jaki), "od", len(centri))
    for kubit, jacina in sorted(centri_jaki, key=lambda x: -x[1]):
        print("centar", kubit, "jacina", jacina,
              "bez_h" if kubit in bez_h else "-")
    print("CENTRI BEZ JACINE U TRAMPOLINI", centri_slabi)
    # jaki koji nisu centri, kandidati za roditelja
    kandidati = [(k, x) for k, x in rang_jaki if k not in centri]
    print("JAKI KANDIDATI NISU CENTRI 10")
    for kubit, jacina in kandidati[:10]:
        print("kandidat", kubit, "jacina", jacina,
              "bez_h" if kubit in bez_h else "-")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()