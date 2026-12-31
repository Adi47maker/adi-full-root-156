# backup_provjera.py qp=1
# provjera backupa, samo gleda, nista ne kopira ne brise
import json
import hashlib
import glob
import os
import shutil

PUTANJE = [
    r"C:\ADI_418\0\110100010",
    r"C:\ADI_418",
    r"D:\ADI_418",
    r"E:\ADI_418",
    r"F:\ADI_418",
    r"D:\110100010",
    r"E:\110100010",
    r"F:\110100010",
]

def main():
    print("BACKUP PROVJERA qp=1")
    print("trenutni folder", os.getcwd())
    print("py ovdje", len(glob.glob("*.py")))
    print("json ovdje", len(glob.glob("*.json")))
    print("DISKOVI")
    diskovi = []
    for slovo in "CDEFGHIJ":
        korijen = slovo + ":\\"
        if os.path.exists(korijen):
            ukupno, koristeno, slobodno = shutil.disk_usage(korijen)
            print(korijen, "ukupno GB", round(ukupno / 1024 ** 3, 2),
                  "slobodno GB", round(slobodno / 1024 ** 3, 2))
            diskovi.append({"disk": korijen,
                            "ukupno_gb": ukupno / 1024 ** 3,
                            "slobodno_gb": slobodno / 1024 ** 3})
        else:
            print(korijen, "nema")
    print("PUTANJE BACKUPA")
    nadjeno = []
    for putanja in PUTANJE:
        postoji = os.path.exists(putanja)
        print(putanja, postoji)
        if postoji:
            nadjeno.append(putanja)
    print("nadjeno putanja", len(nadjeno), nadjeno)
    print("PECAT")
    for ime in ["pecat_svi.json", "zavrsna_svi.json",
                "plan_ru_ab.json"]:
        print(ime, os.path.exists(ime),
              os.path.getsize(ime) if os.path.exists(ime) else 0)
    print("PRAVILO")
    print("jedan disk nije backup")
    print("git cuva zakljucane fajlove, ne svih 645")
    print("645 fajlova 2 GB zivi samo ovdje dok se ne kopira")
    print("backup znaci druga kopija na drugom disku ili USB")
    print("ova skripta nista nije kopirala i nista obrisala")
    zapis = {"qp": 1, "folder": os.getcwd(),
             "py": len(glob.glob("*.py")),
             "json": len(glob.glob("*.json")),
             "diskovi": diskovi, "nadjeno": nadjeno,
             "fali_jos": ["druga kopija na drugom disku",
                          "RU dolazak", "A B dokaz"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("backup_provjera.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno backup_provjera.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()