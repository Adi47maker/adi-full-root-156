# UPISI KRUG 111 qp = 1
# Upisuje krug 9 od 9 u CHANGELOG i VEZE.
# Lokalno, bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

oznaka = "krug 9 od 9, 111.02 s"

# 1 CHANGELOG: ispod ## 2026-12-30, najnovije gore
s = open("CHANGELOG.md", encoding="utf-8").read()
if oznaka in s:
    print("CHANGELOG vec ima krug, ne upisujem dvaput")
else:
    upis = (
        "- provjeri_sve.py krug 9 od 9, 111.02 s, palo 0: "
        "sigil 0.25 s, baze 22.15 s, struktura 37.4 s, "
        "lanac 0.18 s, mozak 44.08 s, zdravlje svih 156 "
        "1.01 s, puls srce mozak, puls celije 2.8 s, "
        "v196 0.12 s, git 0 0, commit 1f7f203, "
        "prije 650.93 s sa 8 i 378.99 s sa 9, "
        "nista prekriveno ni prekrizeno, qp = 1\n"
    )
    meta = "## 2026-12-30\n"
    assert meta in s, "nema datuma u CHANGELOG"
    s = s.replace(meta, meta + upis, 1)
    open("CHANGELOG.md", "w", encoding="utf-8").write(s)
    print("CHANGELOG upisan krug 9 od 9, 111.02 s")

# 2 VEZE: novi segment prije Komande koja sve veze
s = open("VEZE_SVI_SEGMENTI.md", encoding="utf-8").read()
if oznaka in s:
    print("VEZE vec ima krug, ne upisujem dvaput")
else:
    segment = (
        "## Krug 9 od 9, 111.02 s\n\n"
        "- provjeri_sve.py veze svih 9 provjera u jednu komandu: "
        "sigil 0.25 s, baze 22.15 s, struktura 37.4 s, "
        "lanac 0.18 s, mozak 44.08 s, zdravlje svih 156 "
        "1.01 s, puls srce mozak 0101/1010, puls celije "
        "2.8 s, v196 teret puls 0.12 s\n"
        "- ukupno 111.02 s, palo 0, prije 650.93 s sa 8 "
        "provjera i 378.99 s sa 9 provjera\n"
        "- baze citaju svaki fajl jednom, struktura i mozak "
        "jednim prolazom, isti brojevi, PY 350 losa sintaksa 0, "
        "JSON 170, CSV 35, veliko slovo 0, SUM 312, "
        "nepostojeci 0, fajlova u gitu 626\n"
        "- zdravlje: najzdraviji 50, najslabiji 112, vaga "
        "78|0|78, lijevo 2.36216 desno 4.725, svih 156 ostaje\n"
        "- git 0 0, zadnji commit 1f7f203, lokalno = GitHub\n"
        "- Istina suma: brzina bez gubitka broja, nista "
        "prekriveno ni prekrizeno, qp = 1\n\n"
    )
    meta = "## Komanda koja sve veže"
    assert meta in s, "nema Komande u VEZE"
    s = s.replace(meta, segment + meta, 1)
    open("VEZE_SVI_SEGMENTI.md", "w", encoding="utf-8").write(s)
    print("VEZE upisan segment krug 9 od 9, 111.02 s")

print("qp = 1")