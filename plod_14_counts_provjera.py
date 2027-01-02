# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_counts_provjera.py ANALIZATOR MJERI TACNO
import json
import hashlib
import time
import random

SEED = 418
qp = 1
SHOTS = 20000

def sha256_tekst(tekst):
    return hashlib.sha256(tekst.encode("utf-8")).hexdigest()

def sha256_fajl(ime):
    try:
        with open(ime, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except FileNotFoundError:
        return None

def analiziraj(counts, aktivni, maska, plodovi, prag=0.08):
    ukupno = sum(counts.values())
    jedinice = {v: 0 for v in aktivni}
    suma_hamming = 0
    pogodak_maska = 0
    pogodak_ogledalo = 0
    for bitstring, broj in counts.items():
        bitovi = bitstring.replace(" ", "")[::-1]
        suma_hamming += bitovi.count("1") * broj
        for i, v in enumerate(aktivni):
            if bitovi[i] == "1":
                jedinice[v] += broj
        if all(int(bitovi[i]) == maska[v]
               for i, v in enumerate(aktivni)):
            pogodak_maska += broj
        if all(int(bitovi[i]) == 1 - maska[v]
               for i, v in enumerate(aktivni)):
            pogodak_ogledalo += broj
    prosjek_jedinica = suma_hamming / ukupno
    prosjek_nula = len(aktivni) - prosjek_jedinica
    slabi = []
    for v in aktivni:
        p1 = jedinice[v] / ukupno
        if abs(p1 - 0.5) > prag:
            slabi.append({"kubit": v, "p1": round(p1, 4),
                          "odstupanje": round(
                              abs(p1 - 0.5), 4),
                          "stanje": plodovi[v]["stanje"]})
    slabi.sort(key=lambda x: -x["odstupanje"])
    return {"ukupno_shotova": ukupno,
            "prosjek_nula": round(prosjek_nula, 4),
            "prosjek_jedinica": round(prosjek_jedinica, 4),
            "odstupanje_vage": round(
                abs(prosjek_nula - 78), 4),
            "pogodak_maska": pogodak_maska,
            "pogodak_ogledalo": pogodak_ogledalo,
            "broj_slabih": len(slabi),
            "slabi_top10": slabi[:10]}

def main():
    print("FULL ROOT QVANTUM 0101/1010")
    print("seed 418 vaga 78|0|78")
    print("qp = 1")
    print("PLOD 14 COUNTS PROVJERA")
    pocetak = time.time()
    greske = []
    with open("plod_14_master47_svih156.json",
              encoding="utf-8") as f:
        master47 = json.load(f)
    aktivni = master47["aktivni"]
    plodovi = {p["kubit"]: p for p in master47["plodovi"]}
    with open("plod_14_komande.json", encoding="utf-8") as f:
        maska = json.load(f)["maska"]
    bitovi_maska = "".join(str(maska[v]) for v in aktivni)
    bitovi_ogledalo = "".join(str(1 - maska[v])
                               for v in aktivni)
    counts_ideal = {bitovi_maska[::-1]: SHOTS}
    a_ideal = analiziraj(counts_ideal, aktivni, maska, plodovi)
    print("SEGMENT IDEAL", a_ideal)
    if a_ideal["pogodak_maska"] != SHOTS:
        greske.append("ideal maska nije 20000")
    if a_ideal["pogodak_ogledalo"] != 0:
        greske.append("ideal ogledalo nije 0")
    if a_ideal["odstupanje_vage"] != 0:
        greske.append("ideal vaga nije 0")
    counts_ogledalo = {bitovi_ogledalo[::-1]: SHOTS}
    a_ogledalo = analiziraj(counts_ogledalo, aktivni,
                            maska, plodovi)
    print("SEGMENT OGLEDALO", a_ogledalo)
    if a_ogledalo["pogodak_ogledalo"] != SHOTS:
        greske.append("ogledalo nije 20000")
    if a_ogledalo["pogodak_maska"] != 0:
        greske.append("ogledalo maska nije 0")
    counts_pola = {bitovi_maska[::-1]: SHOTS // 2,
                   bitovi_ogledalo[::-1]: SHOTS // 2}
    a_pola = analiziraj(counts_pola, aktivni, maska, plodovi)
    print("SEGMENT POLA POLA superpozicija", a_pola)
    if a_pola["pogodak_maska"] != SHOTS // 2:
        greske.append("pola maska nije 10000")
    if a_pola["pogodak_ogledalo"] != SHOTS // 2:
        greske.append("pola ogledalo nije 10000")
    if a_pola["broj_slabih"] != 0:
        greske.append("pola slabi nije 0")
    rng = random.Random(SEED)
    counts_sum = {}
    for _ in range(SHOTS):
        bitovi = []
        for v in aktivni:
            bit = maska[v]
            if rng.random() < 0.02:
                bit = 1 - bit
            bitovi.append(str(bit))
        kljuc = "".join(bitovi)[::-1]
        counts_sum[kljuc] = counts_sum.get(kljuc, 0) + 1
    a_sum = analiziraj(counts_sum, aktivni, maska, plodovi)
    print("SEGMENT SUM 2 posto okretanja", a_sum)
    print("SEGMENT SUM razlicitih bitstringova",
          len(counts_sum))
    tacno = len(greske) == 0
    print("SEGMENT COUNTS PROVJERA tacno", tacno,
          "greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "shots": SHOTS,
             "ideal": a_ideal, "ogledalo": a_ogledalo,
             "pola_pola": a_pola, "sum_2posto": a_sum,
             "tacno": tacno,
             "sha256_lanac": {
                 "master51_json": sha256_fajl(
                     "plod_14_master51_plitko.json"),
                 "trampolina_json": sha256_fajl(
                     "plod_14_trampolina_priprema.json")},
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_counts_provjera.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_counts_provjera.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()