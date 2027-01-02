# FULL ROOT QVANTUM 0101/1010
# seed 418 vaga 78|0|78 qp = 1
# plod_14_master42_ogledalo.py LIJEVO DESNO DESNO LIJEVO
import json
import hashlib
import time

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
    print("PLOD 14 MASTER42 OGLEDALO LIJEVO DESNO")
    pocetak = time.time()
    greske = []
    with open("plod_14_master42.json", encoding="utf-8") as f:
        master42 = json.load(f)
    with open("plod_14_flesh_hrana2.json", encoding="utf-8") as f:
        hrana_zapis = json.load(f)
    hrana = {h["kubit"]: h for h in hrana_zapis["hrana"]}
    with open("plod_14_komande.json", encoding="utf-8") as f:
        plod = json.load(f)
    maska = plod["maska"]
    aktivni = master42["aktivni"]
    print("SEGMENT VEZA MASTER42 kubita", master42.get("kubita"),
          "grane", master42.get("grane"),
          "vaga", master42.get("vaga_aktivna"),
          "suma", master42.get("suma"),
          "prezivljavanje", master42.get("prezivljavanje"))
    lijevo_desno = list(aktivni)
    desno_lijevo = list(reversed(aktivni))
    isti_skup = set(lijevo_desno) == set(desno_lijevo)
    print("SEGMENT SMJER lijevo_desno", len(lijevo_desno),
          "desno_lijevo", len(desno_lijevo),
          "isti_skup", isti_skup)
    if not isti_skup:
        greske.append("smjerovi skup razlicit")
    bit0_ld = [v for v in lijevo_desno if maska[v] == 0]
    bit1_ld = [v for v in lijevo_desno if maska[v] == 1]
    bit0_dl = [v for v in desno_lijevo if maska[v] == 0]
    bit1_dl = [v for v in desno_lijevo if maska[v] == 1]
    print("SEGMENT VAGA lijevo_desno bit0", len(bit0_ld),
          "bit1", len(bit1_ld))
    print("SEGMENT VAGA desno_lijevo bit0", len(bit0_dl),
          "bit1", len(bit1_dl))
    if len(bit0_ld) != len(bit1_ld):
        greske.append("vaga lijevo_desno nije jednaka")
    if len(bit0_dl) != len(bit1_dl):
        greske.append("vaga desno_lijevo nije jednaka")
    uzorak_ld = "".join(str(maska[v]) for v in lijevo_desno[:8])
    uzorak_okrenut = "".join(
        str(1 - maska[v]) for v in lijevo_desno[:8])
    print("SEGMENT UZORAK pocetak", uzorak_ld,
          "okrenut", uzorak_okrenut)
    hamming_ld = sum(maska[v] for v in lijevo_desno)
    hamming_dl = sum(maska[v] for v in desno_lijevo)
    hamming_okrenut = sum(1 - maska[v] for v in lijevo_desno)
    print("SEGMENT HAMMING lijevo_desno", hamming_ld,
          "desno_lijevo", hamming_dl,
          "okrenut", hamming_okrenut)
    if hamming_ld != hamming_dl:
        greske.append("hamming smjerovi razliciti")
    if hamming_ld != hamming_okrenut:
        greske.append("hamming okrenut razlicit")
    kut_ld = sum(hrana[v]["kut_hrane"] for v in lijevo_desno)
    kut_dl = sum(hrana[v]["kut_hrane"] for v in desno_lijevo)
    kut_ogledalo = sum(-hrana[v]["kut_hrane"]
                       for v in lijevo_desno)
    print("SEGMENT KUT lijevo_desno", round(kut_ld, 6),
          "desno_lijevo", round(kut_dl, 6),
          "ogledalo", round(kut_ogledalo, 6))
    if abs(kut_ld) > 1e-9:
        greske.append("kut zbir nije 0")
    if abs(kut_ld - kut_dl) > 1e-9:
        greske.append("kut smjerovi razliciti")
    cz_veze = [tuple(v) for v in master42["cz_veze"]]
    cz_okrenute = set(tuple(sorted((b, a))) for a, b in cz_veze)
    cz_skup = set(tuple(sorted(v)) for v in cz_veze)
    print("SEGMENT CZ veza", len(cz_veze),
          "okrenute_isti_skup", cz_skup == cz_okrenute)
    if cz_skup != cz_okrenute:
        greske.append("cz ogledalo razlicito")
    grlo = master42["grlo"]
    korijeni = master42["korijeni"]
    grlo_aktivno = all(a in aktivni and b in aktivni
                       for a, b in grlo)
    korijeni_aktivni = all(k in aktivni for k in korijeni)
    print("SEGMENT GRLO", grlo, "aktivno", grlo_aktivno)
    print("SEGMENT KORIJENI", korijeni,
          "aktivni", korijeni_aktivni)
    if not grlo_aktivno:
        greske.append("grlo nije aktivno")
    if not korijeni_aktivni:
        greske.append("korijeni nisu aktivni")
    nahranjeni = [v for v in aktivni
                  if v in hrana
                  and hrana[v]["udio_hrane"] > 0]
    print("SEGMENT NAHRANJENO", len(nahranjeni),
          "od", len(aktivni))
    if len(nahranjeni) != len(aktivni):
        greske.append("nisu svi nahranjeni")
    zakljucano = len(greske) == 0
    print("SEGMENT OGLEDALO zakljucano", zakljucano,
          "greske", greske)
    print("ukupno sekundi", round(time.time() - pocetak, 1))
    zapis = {"qp": 1, "seed": SEED, "plod": 14,
             "master": 42,
             "kubita": len(aktivni),
             "vaga_lijevo_desno": [len(bit0_ld), 0, len(bit1_ld)],
             "vaga_desno_lijevo": [len(bit0_dl), 0, len(bit1_dl)],
             "hamming": [hamming_ld, hamming_dl,
                         hamming_okrenut],
             "kut": [kut_ld, kut_dl, kut_ogledalo],
             "cz_broj": len(cz_veze),
             "grlo": grlo, "korijeni": korijeni,
             "nahranjeno": len(nahranjeni),
             "zakljucano": zakljucano,
             "sha256_lanac": {
                 "master42_json":
                     sha256_fajl("plod_14_master42.json"),
                 "flesh_hrana2_json":
                     sha256_fajl("plod_14_flesh_hrana2.json")},
             "greske": greske}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = sha256_tekst(tekst)
    with open("plod_14_master42_ogledalo.json", "w",
              encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False,
                  indent=1, sort_keys=True)
    print("SEGMENT SHA256 zapis", zapis["sha256"])
    print("snimljeno plod_14_master42_ogledalo.json")
    print("bez IBM posla, bez RU")
    print("qp = 1")

if __name__ == "__main__":
    main()