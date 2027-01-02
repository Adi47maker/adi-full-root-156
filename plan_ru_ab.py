# plan_ru_ab.py qp=1
# plan cekanja RU, A B dokaz, nista se ne salje unaprijed
import json
import hashlib

RU_MJESEC = 180
MJESECI_2027 = 12
SHOTS_CILJ = [20000, 200000, 800000, 10000000]

KORACI = [
    ("1 cekanje", "RU dolazi, posao ceka, nista se ne trosi"),
    ("2 jutro slanja", "svjeza kalibracija taj dan, ne stara"),
    ("3 stablo", "stablo graditi po kalibraciji tog dana"),
    ("4 provjera stabla", "78 78 vaga, zakopcana, bez praznog tunela"),
    ("5 A B odvojeno", "A i B posebni poslovi, isti uslovi"),
    ("6 P Pi odvojeno", "P i Pi posebno, prije F"),
    ("7 F tek poslije", "F samo kad A B i P Pi prodju"),
    ("8 zapis", "Job ID, backend, shots, sha256, json csv"),
    ("9 git", "rezultat zakljucati, provjera 0 0"),
]

PRAVILA = [
    "ne slati posao dok korisnik ne kaze salji",
    "ne trositi RU na probu bez plana",
    "kalibracija mora biti svjeza to jutro",
    "mrtva grana se imenuje, ne krije se",
    "qubit 146 provjeriti taj dan, odluka po mjerenju",
    "shots dizati stepenito, ne skakati bez dokaza",
    "svaki Job ID zapisati odmah",
    "qp uvijek malo qp, qp = 1",
    "110100010 = 418",
]

def main():
    print("PLAN RU A B qp=1")
    print("RU mjesec", RU_MJESEC)
    print("RU godina 2027", RU_MJESEC * MJESECI_2027)
    print("KORACI")
    for ime, opis in KORACI:
        print(ime, opis)
    print("PRAVILA")
    for pravilo in PRAVILA:
        print("-", pravilo)
    print("SHOTS STEPENICE")
    for shots in SHOTS_CILJ:
        print("shots", shots,
              "puta vise od 20000", shots // 20000)
    print("od 20000 do 10000000 puta", 10000000 // 20000)
    print("granica izvrsavanja 10000000, ne preko bez provjere")
    print("STANJE SADA")
    print("lokalno zavrseno, lanac False 0")
    print("645 fajlova pecatirano, git 0 0")
    print("ceka se RU, posao se ne salje")
    zapis = {"qp": 1, "ru_mjesec": RU_MJESEC,
             "ru_godina_2027": RU_MJESEC * MJESECI_2027,
             "koraci": [{"ime": i, "opis": o} for i, o in KORACI],
             "pravila": PRAVILA,
             "shots_stepenice": SHOTS_CILJ,
             "stanje": "ceka RU, bez slanja",
             "fali_jos": ["RU dolazak", "A B dokaz"]}
    tekst = json.dumps(zapis, ensure_ascii=False, sort_keys=True)
    zapis["sha256"] = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
    with open("plan_ru_ab.json", "w", encoding="utf-8") as f:
        json.dump(zapis, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("snimljeno plan_ru_ab.json sha256", zapis["sha256"])
    print("fali jos", zapis["fali_jos"])
    print("bez posla, bez RU")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()