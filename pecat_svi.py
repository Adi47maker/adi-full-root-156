# pecat_svi.py qp=1
# vanjski pecat svih py i json, fajlovi se ne diraju
import json
import hashlib
import glob
import os

# clan, ime py bez nastavka, ime json bez nastavka
LANAC = [
    ("kvantno_kapije", "kvantno_kapije", "kvantno_kapije"),
    ("stablo_balans_78", "stablo_balans_78", "stablo_78"),
    ("kalibracija_svjeza", "kalibracija_svjeza", "kalibracija_svjeza"),
    ("periodni_sistem", "periodni_sistem", "periodni_sistem"),
    ("stanja_118", "stanja_118", "stanja_118"),
    ("molekula_lijek", "molekula_lijek", "molekula_lijek"),
    ("dnk_kod", "dnk_kod", "dnk_kod"),
    ("biologija_dnk", "biologija_dnk", "biologija_dnk"),
    ("zivot_zvijezde", "zivot_zvijezde", "zivot_zvijezde"),
    ("zivot_zemlje", "zivot_zemlje", "zivot_zemlje"),
    ("evolucija_covjeka", "evolucija_covjeka", "evolucija_covjeka"),
    ("relativnost_gama", "relativnost_gama", "relativnost_gama"),
    ("crne_rupe", "crne_rupe", "crne_rupe"),
    ("entropija", "entropija", "entropija"),
    ("zavrsna_svi", "zavrsna_svi", "zavrsna_svi"),
]

def sha_fajla(ime):
    h = hashlib.sha256()
    with open(ime, "rb") as f:
        while True:
            dio = f.read(1024 * 1024)
            if not dio:
                break
            h.update(dio)
    return h.hexdigest()

def vrsta(ime):
    if ime.endswith("_mem.json"):
        return "mem"
    if ime.startswith("super_full_root"):
        return "super_full_root"
    if ime.startswith("full_root"):
        return "full_root"
    if ime.startswith("adi_v"):
        return "adi_v"
    if ime.startswith("adi_"):
        return "adi"
    return "segment"

def main():
    print("PECAT SVI qp=1")
    fajlovi = sorted(glob.glob("*.py") + glob.glob("*.json"))
    fajlovi = [f for f in fajlovi if f != "pecat_svi.json"]
    print("fajlova ukupno", len(fajlovi))
    brojanje = {}
    ukupna_velicina = 0
    rezultati = []
    for ime in fajlovi:
        v = vrsta(ime)
        brojanje[v] = brojanje.get(v, 0) + 1
        velicina = os.path.getsize(ime)
        ukupna_velicina += velicina
        rezultati.append({"ime": ime, "vrsta": v,
                          "velicina": velicina,
                          "sha256_fajla": sha_fajla(ime)})
    for v in sorted(brojanje):
        print("vrsta", v, brojanje[v])
    print("ukupna velicina bajta", ukupna_velicina)
    print("ukupno MB", round(ukupna_velicina / 1024 / 1024, 2))
    print("LANAC SEGMENTA")
    imena = set(fajlovi)
    false_broj = 0
    lanac_zapis = []
    for clan, py_ime, json_ime in LANAC:
        py = py_ime + ".py" in imena
        js = json_ime + ".json" in imena
        if not py or not js:
            false_broj += 1
        print(clan, "py", py_ime + ".py", py,
              "json", json_ime + ".json", js)
        lanac_zapis.append({"clan": clan, "py": py_ime + ".py",
                            "py_postoji": py,
                            "json": json_ime + ".json",
                            "json_postoji": js})
    print("clanova sa False", false_broj)
    zapis = {"qp": 1, "fajlova": len(fajlovi),
             "brojanje": brojanje,
             "ukupna_velicina": ukupna_velicina,
             "lanac": lanac_zapis, "false_broj": false_broj,
             "fajlovi": rezultati,
             "fali_jos": ["git zakljucati pecat",
                          "cekati RU za A B dokaz"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("pecat_svi.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno pecat_svi.json sha256", zapis["sha256"])
    print("fajlovi se nisu dirali, pecat je vanjski")
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()