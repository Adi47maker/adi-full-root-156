# UPISI KRUG 75 qp = 1
# Krug 9 od 9, 75.66 s u CHANGELOG i VEZE,
# README, ALATI i INDEX sa 84.2 na 75.66.
# Lokalno, bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

oznaka = "krug 9 od 9, 75.66 s"

s = open("CHANGELOG.md", encoding="utf-8").read()
if oznaka in s:
    print("CHANGELOG vec ima krug 75, ne upisujem dvaput")
else:
    upis = (
        "- provjeri_sve.py krug 9 od 9, 75.66 s, palo 0: "
        "sigil 0.26 s, baze bajt 21.39 s SUM 314 SUM sa "
        "kvacicom 201, lanac 0.13 s, zdravlje svih 156 "
        "1.03 s, puls celije 2.84 s, v196 0.17 s, git 0 0, "
        "commit e58a41a, prije 84.2 s, 111.02 s, 378.99 s "
        "i 650.93 s, nista prekriveno ni prekrizeno, qp = 1\n"
    )
    meta = "## 2026-12-30\n"
    assert meta in s, "nema datuma u CHANGELOG"
    s = s.replace(meta, meta + upis, 1)
    open("CHANGELOG.md", "w", encoding="utf-8").write(s)
    print("CHANGELOG upisan krug 9 od 9, 75.66 s")

s = open("VEZE_SVI_SEGMENTI.md", encoding="utf-8").read()
if oznaka in s:
    print("VEZE vec ima krug 75, ne upisujem dvaput")
else:
    segment = (
        "## Krug 9 od 9, 75.66 s\n\n"
        "- sve tri bajt verzije u krugu: baze, mozak, "
        "struktura, baze 21.39 s, SUM 314, SUM sa kvacicom "
        "201 istinito, granica za kvacicu pisana rukom\n"
        "- krug ukupno 75.66 s, palo 0, prije 84.2 s, "
        "111.02 s, 378.99 s i 650.93 s\n"
        "- sigil 0.26 s, lanac 0.13 s, zdravlje svih 156 "
        "1.03 s, centar 77 rang 35, centar 78 rang 108, "
        "vaga 78|0|78, lijevo 2.36216 desno 4.725\n"
        "- puls srce mozak snaga 74.2412 i 74.6592, "
        "puls celije 2.84 s, v196 0.17 s, git 0 0, "
        "zadnji commit e58a41a\n"
        "- Istina suma: brzina bez gubitka broja, svih 156 "
        "ostaje, nista prekriveno ni prekrizeno, qp = 1\n\n"
    )
    meta = "## Komanda koja sve veže"
    assert meta in s, "nema Komande u VEZE"
    s = s.replace(meta, segment + meta, 1)
    open("VEZE_SVI_SEGMENTI.md", "w", encoding="utf-8").write(s)
    print("VEZE upisan segment krug 9 od 9, 75.66 s")

for dok in ("README.md", "ALATI.md", "INDEX.md"):
    s = open(dok, encoding="utf-8").read()
    if "84.2" in s:
        s = s.replace("84.2", "75.66")
        open(dok, "w", encoding="utf-8").write(s)
        print(dok, "nadogradjen na 75.66 s")
    else:
        print(dok, "nema 84.2, ne diram")

print("qp = 1")