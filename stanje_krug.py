# stanje_krug.py qp=1
# stanje kruga, zatvoreno i otvoreno, bez izmisljanja
import json
import hashlib
import os

ZATVORENO = [
    "segmenti lokalno zavrseni, fali jos prazna lista",
    "lanac 15 clanova False 0",
    "pecat 645 fajlova vanjski sha256",
    "plan RU A B zapisan, bez slanja",
    "backup provjera, samo C disk imenovan",
    "backup ZIP 37 fajlova, 88380 bajta",
    "ZIP procitan nazad, sha isti True",
    "git zakljucano, provjera 0 0",
]

OTVORENO = [
    "USB ili drugi disk za pravi backup",
    "RU dolazak 180 mjesecno",
    "A B dokaz na hardveru",
    "P Pi odvojeno prije F",
    "qubit 146 odluka po mjerenju tog dana",
]

NE_RADI_SE = [
    "ne salje se posao dok korisnik ne kaze salji",
    "ne trosi se RU unaprijed",
    "ne diraju se stari fajlovi",
    "ne preimenuju se fajlovi naknadno",
    "qp nikad veliko, uvijek malo qp",
]

def main():
    print("STANJE KRUG qp=1")
    print("110100010 = 418, qp = 1")
    print("ZATVORENO", len(ZATVORENO))
    for stavka in ZATVORENO:
        print("OK", stavka)
    print("OTVORENO", len(OTVORENO))
    for stavka in OTVORENO:
        print("CEKA", stavka)
    print("NE RADI SE", len(NE_RADI_SE))
    for stavka in NE_RADI_SE:
        print("NE", stavka)
    for ime in ["pecat_svi.json", "plan_ru_ab.json",
                "backup_zip.json", "backup_citaj.json"]:
        print(ime, os.path.exists(ime))
    zip_putanja = r"C:\ADI_418\BACKUP_418\adi_backup_segmenti_418.zip"
    print("zip postoji", os.path.exists(zip_putanja))
    zapis = {"qp": 1, "zatvoreno": ZATVORENO,
             "otvoreno": OTVORENO, "ne_radi_se": NE_RADI_SE,
             "fali_jos": OTVORENO}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("stanje_krug.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno stanje_krug.json sha256", zapis["sha256"])
    print("krug zatvoren lokalno, otvoren samo prema RU")
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()