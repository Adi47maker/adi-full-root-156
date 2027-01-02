# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_master50_jedno_kolo.py SVE U JEDNO KOLO ZAKOPCANO
import json
import hashlib
import time
import csv
import os
import shutil
import math
import random
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from plod_14_tezinsko_stablo import KORIJENI
from qiskit import QuantumCircuit, qasm2

SEED = 418
qp = 1
KOMANDE_11 = ["STVORI", "PROMATRAJ", "ISTRAŽI", "PROUČI",
              "IZMJERI", "IZRAČUNAJ", "PRIMIJETI", "RAZRADI",
              "ELABORIRAJ", "NADOGRADI", "IZVJESTI"]
KOMANDE_STANJA = ["ZAMRZNI", "ZAKLJUČAJ", "OTKLJUČAJ",
                  "OGLEDAJ", "ZATVORI"]
GLAS = {"korijen": "mmm", "hrana": "sus",
        "otkucaj": "tik-tak", "cz": "bum",
        "debelo": "skrip", "list_xy4": "sss",
        "grlo": "glu-glu", "mjerenje": "tras",
        "siroce": "tisina"}
SEGMENTI = [
    "korijen_zima", "tezinsko_stablo", "vaga_78_0_78",
    "grlo", "hrana", "lijek_pamcenje", "uloge",
    "glas", "komande_11", "komande_stanja",
    "superpozicija_0101_1010", "cz_stablo",
    "xy4_stit", "twirling_418", "ogledalo",
    "siroce_146", "mjerenje", "counts_analiza",
    "mapa", "csv_qasm", "sha256_backup"]

def sha256_tekst(tekst):
    return hashlib.sha256(tekst.encode("utf-8")).hexdigest()

def sha256_fajl(ime):
    try:
        with open(ime, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except FileNotFoundError:
        return None

def analiziraj_counts(counts, aktivni, maska, plodovi,
                      prag=0.08):
    ukupno = sum(counts.values())
    if ukupno == 0:
        return {"greska": "counts prazan"}
    jedinice = {v: 0 for v in aktivni}
    suma_hamming = 0
    pogodak_maska = 0
    pogodak_ogledalo = 0
    for bitstring, broj in counts.items():
        bitovi = bitstring.replace(" ", "")[::-1]
        suma_hamming += bitovi.count("1") * broj
        for i, v in enumerate(aktivni):
            if i < len(bitovi) and bitovi[i] == "1":
                jedinice[v] += broj
        if all(i < len(bitovi)
               and int(bitovi[i]) == maska[v]
               for i, v in enumerate(aktivni)):
            pogodak_maska += broj
        if all(i < len(bitovi)
               and int(bitovi[i]) == 1 - maska[v]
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
            "slabi_kubiti": slabi}

def main():
    print("FULL ROOT QVANTUM 0101/1010")
    print("seed 418 vaga 78|0|78")
    print("qp = 1")
    print("PLOD 14 MASTER50 JEDNO KOLO SVE POVEZANO")
    pocetak = time.time()
    greske = []
    if qp != 1 or int("110100010", 2) != 418:
        greske.append("qp ili kljuc pogresan")
    for i, segment in enumerate(SEGMENTI):
        print("SEGMENT POSTOJANJA", i, segment,
              "komanda", KOMANDE_11[i % 11],
              "stanje", KOMANDE_STANJA[i % 5],
              "superpozicija 0101 i 1010 u isto vrijeme")
    with open("plod_14_master47_svih156.json",
              encoding="utf-8") as f:
        master47 = json.load(f)
    aktivni = master47["aktivni"]
    roditelj = {int(k): v
                for k, v in master47["roditelj"].items()}
    djeca = {int(k): v
             for k, v in master47["djeca"].items()}
    plodovi = {p["kubit"]: p for p in master47["plodovi"]}
    listovi = master47.get("listovi", [])
    with open("plod_14_korijen_zima.json",
              encoding="utf-8") as f:
        zima = json.load(f)
    nosi = {o["kubit"]: o["plodova_nosi"]
            for o in zima["opterecenje"]}
    deblo = [v for v in aktivni if nosi.get(v, 1) >= 20]
    lijek = {}
    if os.path.exists("plod_14_lijek_pamcenje.json"):
        with open("plod_14_lijek_pamcenje.json",
                  encoding="utf-8") as f:
            lijek_zapis = json.load(f)
        lijek = {int(k): v for k, v in
                 lijek_zapis.get("lijek", {}).items()}
    else:
        for v in aktivni:
            p = plodovi[v]
            bolest = 0.0
            if p["stanje"] == "otrov":
                bolest += 1.0
            elif p["stanje"] == "bolestan":
                bolest += 0.5
            bolest += min(p["pritisak"] * 10.0, 0.5)
            bolest += min((p["readout"] or 0) * 5.0, 0.5)
            if p["roditelj"] is None and v not in KORIJENI:
                bolest += 1.0
            lijek[v] = {"kubit": v, "bolest": round(bolest, 6),
                        "xy4_ponavljanja": 1 + int(bolest),
                        "stit_deblo": nosi.get(v, 1) >= 20
                        and bolest > 0.5}
    print("SEGMENT LIJEK plodova", len(lijek),
          "niko se ne progoni")
    with open("plod_14_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska = plod["maska"]
    iste = plod["iste_veze"]
    indeks = {v: i for i, v in enumerate(aktivni)}
    bit0 = [v for v in aktivni if maska[v] == 0]
    bit1 = [v for v in aktivni if maska[v] == 1]
    print("SEGMENT VAGA bit0", len(bit0), "bit1", len(bit1),
          "korijeni", KORIJENI, "grlo", iste,
          GLAS["grlo"], "deblo", deblo)
    if len(bit0) != 78 or len(bit1) != 78:
        greske.append("vaga nije 78|0|78")
    siroce = [v for v in aktivni
              if v not in KORIJENI
              and roditelj.get(v) is None]
    uloge = {}
    for v in aktivni:
        if v in KORIJENI:
            uloge[v] = "KORIJEN"
        elif v in siroce:
            uloge[v] = "SIROCE"
        elif v in deblo:
            uloge[v] = "DEBLO_RODITELJ"
        elif v in listovi:
            uloge[v] = "LIST"
        elif djeca.get(v):
            uloge[v] = "GRANA_RODITELJ"
        else:
            uloge[v] = "PLOD"
    for uloga in sorted(set(uloge.values())):
        clanovi = [v for v in aktivni if uloge[v] == uloga]
        print("SEGMENT ULOGA", uloga, len(clanovi), clanovi)
    glad = {0: 0.0, 1: 0.0}
    tezina = {}
    for v in aktivni:
        bolest = lijek.get(v, {}).get("bolest", 0.0)
        tezina[v] = plodovi[v]["pritisak"] * (1.0 + bolest)
        glad[maska[v]] += tezina[v]
    hrana = {}
    for v in aktivni:
        udio = tezina[v] / glad[maska[v]]
        znak = 1.0 if maska[v] == 0 else -1.0
        hrana[v] = {"kubit": v, "udio_hrane": udio,
                    "kut_hrane": znak * math.pi * udio,
                    "bolest": lijek.get(v, {}).get(
                        "bolest", 0.0)}
    print("SEGMENT HRANA nahranjeno", len(hrana), GLAS["hrana"])
    generacije = {}
    for v in aktivni:
        d = plodovi[v]["generacija"]
        if d is not None:
            generacije.setdefault(d, []).append(v)
    dubina_max = max(generacije)
    rng = random.Random(SEED)
    twirl = {}
    for v in aktivni:
        if v not in KORIJENI and v not in siroce:
            twirl[v] = rng.choice(["i", "x", "z", "xz"])
    print("SEGMENT TWIRLING seed 418 veza", len(twirl))
    qc = QuantumCircuit(len(aktivni), len(aktivni))
    for v in bit1:
        qc.x(indeks[v])
    qc.barrier(label="STVORI_VAGA_78_0_78")
    for k in KORIJENI:
        qc.h(indeks[k])
        qc.rz(hrana[k]["kut_hrane"], indeks[k])
    qc.barrier(label="OTKLJUCAJ_KORIJENI")
    print("SEGMENT OTKLJUCAJ korijeni", KORIJENI,
          GLAS["korijen"])
    cz_broj = 0
    for d in range(dubina_max):
        komanda = KOMANDE_11[d % 11]
        for r in [v for v in generacije.get(d, [])
                  if djeca.get(v)]:
            for dijete in djeca[r]:
                t = twirl.get(dijete, "i")
                if "x" in t:
                    qc.x(indeks[dijete])
                if "z" in t:
                    qc.z(indeks[dijete])
                qc.h(indeks[dijete])
                qc.cz(indeks[r], indeks[dijete])
                qc.h(indeks[dijete])
                if "z" in t:
                    qc.z(indeks[dijete])
                if "x" in t:
                    qc.x(indeks[dijete])
                qc.rz(hrana[dijete]["kut_hrane"],
                      indeks[dijete])
                cz_broj += 1
        qc.barrier(label="ZAKLJUCAJ_SLOJ_" + str(d))
        print("SEGMENT ZAKLJUCAJ sloj", d, "->", d + 1,
              "komanda", komanda,
              GLAS["otkucaj"], GLAS["cz"],
              "superpozicija 0101 1010")
    cz_ocekivano = len(aktivni) - len(KORIJENI) - len(siroce)
    print("SEGMENT CZ STABLO broj", cz_broj,
          "ocekivano", cz_ocekivano,
          "racun 156-2-1")
    if cz_broj != cz_ocekivano:
        greske.append("cz stablo nije 153")
    for v in siroce:
        qc.h(indeks[v])
        qc.rz(hrana[v]["kut_hrane"], indeks[v])
        print("SEGMENT SIROCE kubit", v, GLAS["siroce"],
              "readout", plodovi[v]["readout"])
    qc.barrier(label="ZAMRZNI_XY4")
    xy4_broj = 0
    for v in aktivni:
        ponavlja = 0
        if v in listovi:
            ponavlja = lijek.get(v, {}).get(
                "xy4_ponavljanja", 1)
        elif lijek.get(v, {}).get("stit_deblo"):
            ponavlja = lijek[v].get("xy4_ponavljanja", 1)
        for _ in range(ponavlja):
            qc.x(indeks[v])
            qc.y(indeks[v])
            qc.x(indeks[v])
            qc.y(indeks[v])
            xy4_broj += 1
    stit = [v for v in aktivni
            if lijek.get(v, {}).get("stit_deblo")]
    print("SEGMENT ZAMRZNI XY4 ukupno", xy4_broj,
          "listovi", len(listovi), "stit_deblo", stit,
          GLAS["list_xy4"], GLAS["debelo"])
    qc.barrier(label="OGLEDAJ_HRANA")
    for v in aktivni:
        qc.rz(-hrana[v]["kut_hrane"], indeks[v])
    print("SEGMENT OGLEDAJ hrana ogledalo lijevo desno",
          "i desno lijevo")
    qc.barrier(label="ZATVORI_MJERENJE")
    for v in aktivni:
        qc.measure(indeks[v], indeks[v])
    print("SEGMENT ZATVORI mjerenje svi", GLAS["mjerenje"])
    vrata = dict(qc.count_ops())
    print("SEGMENT KOLO dubina", qc.depth(),
          "vrata", vrata,
          "ukupno_vrata", sum(vrata.values()),
          "swap", vrata.get("swap", 0))
    if vrata.get("swap", 0) != 0:
        greske.append("ima swap")
    hamming = sum(maska[v] for v in aktivni)
    kut = sum(hrana[v]["kut_hrane"] for v in aktivni)
    print("SEGMENT OGLEDALO hamming", hamming,
          "kut", round(kut, 6))
    if hamming != 78 or abs(kut) > 1e-9:
        greske.append("ogledalo nije zakljucano")
    analiza = None
    if os.path.exists("counts_156.json"):
        with open("counts_156.json", encoding="utf-8") as f:
            counts = json.load(f)
        analiza = analiziraj_counts(
            counts, aktivni, maska, plodovi)
        print("SEGMENT ANALIZA COUNTS", analiza)
    else:
        print("SEGMENT ANALIZA COUNTS ceka rezultat")
    os.makedirs("izvjestaj_418", exist_ok=True)
    qasm_ime = "izvjestaj_418/plod_14_master50.qasm"
    csv_ime = "izvjestaj_418/plod_14_master50_cvorovi.csv"
    with open(qasm_ime, "w", encoding="utf-8") as f:
        f.write(qasm2.dumps(qc))
    with open(csv_ime, "w", newline="",
              encoding="utf-8") as f:
        pisac = csv.writer(f)
        pisac.writerow(["kubit", "uloga", "bit", "generacija",
                        "roditelj", "djeca", "porodica",
                        "stanje", "bolest", "udio_hrane",
                        "twirl"])
        for v in aktivni:
            pisac.writerow([
                v, uloge[v], maska[v],
                plodovi[v]["generacija"], roditelj.get(v),
                ";".join(map(str, djeca.get(v, []))),
                plodovi[v]["porodica"], plodovi[v]["stanje"],
                hrana[v]["bolest"],
                round(hrana[v]["udio_hrane"], 6),
                twirl.get(v, "-")])
    polozaj = {}

    def rasporedi(v, x0, x1, dubina):
        polozaj[v] = ((x0 + x1) / 2.0, dubina)
        dj = djeca.get(v, [])
        if dj:
            sirina = (x1 - x0) / len(dj)
            for i, u in enumerate(dj):
                rasporedi(u, x0 + i * sirina,
                          x0 + (i + 1) * sirina, dubina + 1)

    rasporedi(KORIJENI[0], 0, 77, 0)
    rasporedi(KORIJENI[1], 78, 155, 0)
    for i, v in enumerate(siroce):
        polozaj[v] = (77.5, -2 - i)
    fig, ax = plt.subplots(figsize=(18, 12))
    fig.patch.set_facecolor("#0d1117")
    ax.set_facecolor("#0d1117")
    for v in aktivni:
        r = roditelj.get(v)
        if r is not None:
            ax.plot([polozaj[r][0], polozaj[v][0]],
                    [polozaj[r][1], polozaj[v][1]],
                    color="#f0883e" if v in deblo
                    else "#388bfd",
                    linewidth=3.0 if v in deblo else 1.2,
                    alpha=0.85)
    for a, b in iste:
        ax.plot([polozaj[a][0], polozaj[b][0]],
                [polozaj[a][1], polozaj[b][1]],
                color="#ffd700", linewidth=2.0,
                linestyle="--", alpha=0.9)
    boje = {"KORIJEN": "#ffd700", "SIROCE": "#ff4d4d",
            "DEBLO_RODITELJ": "#f0883e", "LIST": "#2ea043",
            "GRANA_RODITELJ": "#1f6feb", "PLOD": "#58a6ff"}
    for v in aktivni:
        x, y = polozaj[v]
        ax.scatter([x], [y],
                   s=900 if v in KORIJENI else 260,
                   marker="*" if v in KORIJENI else "o",
                   color=boje[uloge[v]],
                   edgecolors="white" if v in KORIJENI
                   else "none", zorder=5)
        if plodovi[v]["stanje"] == "otrov":
            ax.scatter([x], [y], s=450, facecolors="none",
                       edgecolors="#ff4d4d", linewidths=2.2,
                       zorder=6)
        ax.text(x, y, str(v), fontsize=6.5, color="white",
                ha="center", va="center", zorder=7,
                fontweight="bold")
    ax.set_title(
        "FULL ROOT QVANTUM 0101/1010 JEDNO KOLO\n"
        "korijeni 128 i 28, vaga 78|0|78, seed 418, qp = 1",
        color="#f0f6fc", fontsize=14, fontweight="bold")
    ax.axis("off")
    plt.tight_layout()
    png_ime = "plod_14_master50_mapa.png"
    plt.savefig(png_ime, dpi=200, facecolor="#0d1117")
    plt.close()
    print("SEGMENT MAPA", png_ime, sha256_fajl(png_ime))
    zakopcana = len(greske) == 0
    print("SEGMENT MASTER50 JEDNO KOLO zakopcana", zakopcana,
          "greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "master": 50, "segmenti": SEGMENTI,
             "komande_11": KOMANDE_11,
             "komande_stanja": KOMANDE_STANJA,
             "glas": GLAS, "korijeni": KORIJENI,
             "grlo": iste, "deblo": deblo,
             "siroce": siroce, "listovi": listovi,
             "stit_deblo": stit,
             "uloge": {str(k): v for k, v in uloge.items()},
             "hrana": [hrana[v] for v in aktivni],
             "twirl": {str(k): v for k, v in twirl.items()},
             "cz_stablo": cz_broj,
             "cz_ocekivano": cz_ocekivano,
             "xy4_ukupno": xy4_broj,
             "dubina": qc.depth(), "vrata": vrata,
             "swap": vrata.get("swap", 0),
             "hamming": hamming,
             "analiza_counts": analiza,
             "zakopcana": zakopcana,
             "datoteke_sha256": {
                 qasm_ime: sha256_fajl(qasm_ime),
                 csv_ime: sha256_fajl(csv_ime),
                 png_ime: sha256_fajl(png_ime)},
             "sha256_lanac": {
                 "master47_json": sha256_fajl(
                     "plod_14_master47_svih156.json"),
                 "korijen_zima_json": sha256_fajl(
                     "plod_14_korijen_zima.json"),
                 "lijek_pamcenje_json": sha256_fajl(
                     "plod_14_lijek_pamcenje.json"),
                 "master49_json": sha256_fajl(
                     "plod_14_master49_najjaca.json")},
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_master50_jedno_kolo.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    shutil.copy2("plod_14_master50_jedno_kolo.json",
                 "izvjestaj_418/plod_14_master50_manifest.json")
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_master50_jedno_kolo.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()