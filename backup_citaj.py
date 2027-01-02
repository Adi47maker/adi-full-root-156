# backup_citaj.py qp=1
# citanje ZIP nazad, provjera sha, nista se ne raspakuje
import json
import hashlib
import os
import zipfile

ZIP_PUTANJA = r"C:\ADI_418\BACKUP_418\adi_backup_segmenti_418.zip"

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
    print("BACKUP CITAJ qp=1")
    print("zip putanja", ZIP_PUTANJA)
    print("zip postoji", os.path.exists(ZIP_PUTANJA))
    assert os.path.exists(ZIP_PUTANJA)
    velicina = os.path.getsize(ZIP_PUTANJA)
    sha = sha_fajla(ZIP_PUTANJA)
    print("zip velicina bajta", velicina)
    print("zip sha256 sada", sha)
    with open("backup_zip.json", encoding="utf-8") as f:
        zapis_zip = json.load(f)
    sha_zapis = zapis_zip["zip_sha256"]
    print("zip sha256 zapis", sha_zapis)
    print("sha isti", sha == sha_zapis)
    assert sha == sha_zapis
    with zipfile.ZipFile(ZIP_PUTANJA, "r") as z:
        los = z.testzip()
        print("testzip los fajl", los)
        assert los is None
        imena = z.namelist()
        print("fajlova u zip", len(imena))
        for ime in imena:
            info = z.getinfo(ime)
            print("u zip", ime, info.file_size)
        print("pecat u zip", "pecat_svi.json" in imena)
        print("plan u zip", "plan_ru_ab.json" in imena)
        tekst = z.read("plan_ru_ab.json").decode("utf-8")
        plan = json.loads(tekst)
        print("plan iz zip qp", plan["qp"])
        print("plan iz zip fali jos", plan["fali_jos"])
        assert plan["qp"] == 1
    print("ZIP se otvara, cita, sha isti")
    print("nista raspakovano preko originala")
    zapis = {"qp": 1, "zip_putanja": ZIP_PUTANJA,
             "zip_velicina": velicina, "zip_sha256": sha,
             "sha_isti": sha == sha_zapis,
             "fajlova_u_zip": len(imena),
             "fali_jos": ["USB ili drugi disk",
                          "RU dolazak", "A B dokaz"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("backup_citaj.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno backup_citaj.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()