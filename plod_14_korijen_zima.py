# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_korijen_zima.py KORIJEN ZIMI DUBINA DEBLO
import json
import hashlib
import time
import math
from plod_14_tezinsko_stablo import KORIJENI
from plod_14_master4 import ZABRANJENE

SEED = 418

def sha256_tekst(tekst):
    return hashlib.sha256(tekst.encode("utf-8")).hexdigest()

def sha256_fajl(ime):
    try:
        with open(ime, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()
    except FileNotFoundError:
        return None

def main():
    print("FULL ROOT QVANTUM 0101/1010")
    print("seed 418 vaga 78|0|78")
    print("qp = 1")
    print("PLOD 14 KORIJEN ZIMA DUBINA DEBLO GRANE")
    pocetak = time.time()
    greske = []
    with open("plod_14_master47_svih156.json",
              encoding="utf-8") as f:
        master47 = json.load(f)
    aktivni = master47["aktivni"]
    roditelj = {int(k): v
                for k, v in master47["roditelj"].items()}
    djeca = {int(k): v
             for k, v in master47["djeca"].items()}
    plodovi = {p["kubit"]: p for p in master47["plodovi"]}
    print("SEGMENT VEZA MASTER47 kubita",
          master47.get("kubita"),
          "grane", master47.get("grane"),
          "vaga", master47.get("vaga_aktivna"),
          "suma", master47.get("suma"),
          "zakljucano", master47.get("zakljucano"))
    generacije = {}
    for v in aktivni:
        d = plodovi[v]["generacija"]
        if d is not None:
            generacije.setdefault(d, []).append(v)
    dubina_stabla = max(generacije) if generacije else 0
    sirina_max = max(len(g) for g in generacije.values())
    print("SEGMENT DUBINA stabla", dubina_stabla,
          "sirina_max", sirina_max,
          "plodova", len(aktivni))
    for d in sorted(generacije):
        print("SEGMENT GENERACIJA", d,
              "plodova", len(generacije[d]),
              "kubiti", sorted(generacije[d]))
    dubina_potreba = math.ceil(math.log2(len(aktivni) + 1)) - 1
    kapacitet = 2 ** (dubina_potreba + 1) - 1
    print("SEGMENT DUBINA POTREBNA uravnotezeno",
          dubina_potreba,
          "kapacitet_plodova", kapacitet,
          "dubina_nasa", dubina_stabla,
          "dublje_od_potrebe", dubina_stabla - dubina_potreba)
    opterecenje = {}

    def nosi(v):
        ukupno = 1
        pritisak_ukupno = plodovi[v]["pritisak"]
        for u in djeca.get(v, []):
            broj, pritisak_dijete = nosi(u)
            ukupno += broj
            pritisak_ukupno += pritisak_dijete
        opterecenje[v] = {"kubit": v,
                          "plodova_nosi": ukupno,
                          "pritisak_nosi": pritisak_ukupno,
                          "generacija":
                              plodovi[v]["generacija"],
                          "porodica": plodovi[v]["porodica"],
                          "stanje": plodovi[v]["stanje"]}
        return ukupno, pritisak_ukupno

    for k in KORIJENI:
        nosi(k)
    for k in KORIJENI:
        print("SEGMENT KORIJEN nosi", opterecenje[k],
              "djeca", djeca.get(k, []))
    if len(KORIJENI) == 2:
        a = opterecenje[KORIJENI[0]]["plodova_nosi"]
        b = opterecenje[KORIJENI[1]]["plodova_nosi"]
        print("SEGMENT VAGA KORIJENA", a, b,
              "razlika", abs(a - b),
              "ukupno_sa_sirocetom", a + b)
    rang_deblo = sorted(
        opterecenje.values(),
        key=lambda x: x["plodova_nosi"], reverse=True)
    for i, o in enumerate(rang_deblo[:15]):
        print("SEGMENT DEBLO RANG", i, o,
              "djeca", djeca.get(o["kubit"], []))
    grane_opterecene = []
    for v in aktivni:
        r = roditelj.get(v)
        if r is not None and v in opterecenje:
            grane_opterecene.append({
                "grana": [r, v],
                "plodova_nosi":
                    opterecenje[v]["plodova_nosi"],
                "pritisak_nosi":
                    opterecenje[v]["pritisak_nosi"]})
    grane_opterecene.sort(
        key=lambda x: x["plodova_nosi"], reverse=True)
    for i, g in enumerate(grane_opterecene[:10]):
        print("SEGMENT GRANA NOSI RANG", i, g)
    listovi = master47.get("listovi", [])
    print("SEGMENT LISTOVI vrhovi rasta", len(listovi), listovi)
    with open("kalibracija_ibm_kingston.json",
              encoding="utf-8") as f:
        kalibracija = json.load(f)
    cz_mapa = {}
    for kljuc, vrijednost in kalibracija["cz_greska"].items():
        a, b = [int(x) for x in str(kljuc).split("-")]
        cz_mapa[tuple(sorted((a, b)))] = vrijednost
    with open("graf_uzivo.json", encoding="utf-8") as f:
        zapis_graf = json.load(f)
    edges = None
    for backend in zapis_graf["backendi"]:
        ime = backend.get("ime") or backend.get("cip") \
            or backend.get("backend") or "backend"
        if "kingston" in str(ime):
            edges = [(e[0], e[1]) for e in backend["edges"]]
    if edges is None:
        edges = [(e[0], e[1])
                 for e in zapis_graf["backendi"][0]["edges"]]
        greske.append("kingston nije nadjen")
    siroce = [v for v in aktivni
              if v not in KORIJENI
              and roditelj.get(v) is None]
    print("SEGMENT SIROCE bez roditelja", siroce)
    for v in siroce:
        susjedi = sorted(b if a == v else a
                         for a, b in edges if v in (a, b))
        print("SEGMENT SIROCE kubit", v,
              "sirovi_susjedi", susjedi)
        for u in susjedi:
            print("SEGMENT SIROCE VEZA", [v, u],
                  "cz", cz_mapa.get(tuple(sorted((v, u)))),
                  "zabranjena",
                  [v, u] in ZABRANJENE
                  or [u, v] in ZABRANJENE,
                  "susjed_stanje", plodovi[u]["stanje"],
                  "susjed_roditelj", roditelj.get(u),
                  "susjed_generacija",
                  plodovi[u]["generacija"])
    hrana = {h["kubit"]: h for h in master47["hrana"]}
    for k in KORIJENI:
        clanovi = [v for v in aktivni
                   if plodovi[v]["porodica"] == k]
        print("SEGMENT PORODICA korijen", k,
              "plodova", len(clanovi),
              "hrana_udio", round(sum(
                  hrana[v]["udio_hrane"] for v in clanovi), 6),
              "pritisak_ukupno", round(sum(
                  plodovi[v]["pritisak"] for v in clanovi), 6),
              "zdravi", len([v for v in clanovi
                             if plodovi[v]["stanje"]
                             == "zdrav"]),
              "bolesni", len([v for v in clanovi
                              if plodovi[v]["stanje"]
                              == "bolestan"]),
              "otrovni", len([v for v in clanovi
                              if plodovi[v]["stanje"]
                              == "otrov"]))
    print("SEGMENT KORIJEN ZIMA greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "dubina_stabla": dubina_stabla,
             "dubina_potrebna": dubina_potreba,
             "sirina_max": sirina_max,
             "opterecenje": [opterecenje[v]
                             for v in sorted(opterecenje)],
             "deblo_top15": rang_deblo[:15],
             "grane_top10": grane_opterecene[:10],
             "siroce": siroce,
             "sha256_lanac": {
                 "master47_svih156_json": sha256_fajl(
                     "plod_14_master47_svih156.json")},
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_korijen_zima.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_korijen_zima.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()