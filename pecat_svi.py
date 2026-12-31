# pecat_svi.py qp=1
# vanjski pecat svih py i json, fajlovi se ne diraju
import json
import hashlib
import glob
import os

LANAC = [
    "kvantno_kapije", "stablo_78", "kalibracija_svjeza",
    "periodni_sistem", "stanja_118", "molekula_lijek",
    "dnk_kod", "biologija_dnk", "zivot_zvijezde",
    "zivot_zemlje", "evolucija_covjeka", "relativnost_gama",
    "crne_rupe", "entropija", "zavrsna_svi",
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
    for clan in LANAC:
        py = clan + ".py" in imena
        js = clan + ".json" in imena
        print(clan, "py", py, "json", js)
    zapis = {"qp": 1, "fajlova": len(fajlovi),
             "brojanje": brojanje,
             "ukupna_velicina": ukupna_velicina,
             "lanac": LANAC, "fajlovi": rezultati,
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