# backup_zip.py qp=1
# ZIP druga kopija segmenata, isti disk, nije pravi backup
import json
import hashlib
import os
import zipfile

FAJLOVI = [
    "kvantno_kapije.py", "kvantno_kapije.json",
    "stablo_balans_78.py", "stablo_78.json",
    "kalibracija_svjeza.py", "kalibracija_svjeza.json",
    "periodni_sistem.py", "periodni_sistem.json",
    "stanja_118.py", "stanja_118.json",
    "molekula_lijek.py", "molekula_lijek.json",
    "dnk_kod.py", "dnk_kod.json",
    "biologija_dnk.py", "biologija_dnk.json",
    "zivot_zvijezde.py", "zivot_zvijezde.json",
    "zivot_zemlje.py", "zivot_zemlje.json",
    "evolucija_covjeka.py", "evolucija_covjeka.json",
    "relativnost_gama.py", "relativnost_gama.json",
    "crne_rupe.py", "crne_rupe.json",
    "entropija.py", "entropija.json",
    "zavrsna_svi.py", "zavrsna_svi.json",
    "pecat_svi.py", "pecat_svi.json",
    "plan_ru_ab.py", "plan_ru_ab.json",
    "backup_provjera.py", "backup_provjera.json",
    "backup_zip.py",
]

ODREDISTE_FOLDER = r"C:\ADI_418\BACKUP_418"
ZIP_IME = "adi_backup_segmenti_418.zip"

def sha_fajla(putanja):
    h = hashlib.sha256()
    with open(putanja, "rb") as f:
        while True:
            dio = f.read(1024 * 1024)
            if not dio:
                break
            h.update(dio)
    return h.hexdigest()

def main():
    print("BACKUP ZIP qp=1")
    print("fajlova za zip", len(FAJLOVI))
    os.makedirs(ODREDISTE_FOLDER, exist_ok=True)
    zip_putanja = os.path.join(ODREDISTE_FOLDER, ZIP_IME)
    print("zip putanja", zip_putanja)
    ubaceno = []
    fali = []
    with zipfile.ZipFile(zip_putanja, "w",
                         zipfile.ZIP_DEFLATED) as z:
        for ime in FAJLOVI:
            if os.path.exists(ime):
                z.write(ime, arcname=ime)
                ubaceno.append(ime)
                print("ubaceno", ime, os.path.getsize(ime))
            else:
                fali.append(ime)
                print("FALI", ime)
    velicina = os.path.getsize(zip_putanja)
    sha = sha_fajla(zip_putanja)
    print("ubaceno ukupno", len(ubaceno))
    print("fali ukupno", len(fali), fali)
    print("zip velicina bajta", velicina)
    print("zip velicina KB", round(velicina / 1024, 2))
    print("zip sha256", sha)
    print("isti disk C, stiti od brisanja, ne od kvara diska")
    print("pravi backup tek USB ili drugi disk")
    zapis = {"qp": 1, "zip_putanja": zip_putanja,
             "ubaceno": ubaceno, "fali": fali,
             "zip_velicina": velicina, "zip_sha256": sha,
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("backup_zip.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno backup_zip.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()