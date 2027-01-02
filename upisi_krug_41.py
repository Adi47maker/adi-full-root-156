# UPISI KRUG 41 qp = 1
# Novi najbolji krug 9 od 9, 41.93 s na vrata i u historiju.
# Prijasnji najbolji 69.4 s ostaje zapisan. Bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

for fajl in ("README.md", "ALATI.md", "INDEX.md"):
    s = open(fajl, encoding="utf-8").read()
    if "41.93" in s:
        print(fajl, "vec ima 41.93, ne diram")
    elif "69.4" in s:
        n = s.count("69.4")
        s = s.replace("69.4", "41.93")
        open(fajl, "w", encoding="utf-8").write(s)
        print(fajl, "vrata 69.4 -> 41.93, zamjena:", n)
    else:
        print(fajl, "nema 69.4, ne diram")

oznaka = "novi najbolji krug 9 od 9, 41.93 s"
s = open("CHANGELOG.md", encoding="utf-8").read()
if oznaka in s:
    print("CHANGELOG vec ima krug 41, ne upisujem dvaput")
else:
    upis = (
        "- provjeri_sve.py novi najbolji krug 9 od 9, "
        "41.93 s, palo 0, poslije mozak na 4 toka "
        "25.77 na 12.53 s i struktura na 4 toka 21.35 "
        "na 11.15 s, puls celije 2.8 s, v196 0.13 s, "
        "git 0 0, commit 180f9b8, manifest 431, "
        "prijasnji najbolji 69.4 s ostaje u historiji, "
        "nista prekriveno ni prekrizeno, qp = 1\n"
    )
    meta = "## 2026-12-30\n"
    assert meta in s, "nema datuma u CHANGELOG"
    s = s.replace(meta, meta + upis, 1)
    open("CHANGELOG.md", "w", encoding="utf-8").write(s)
    print("CHANGELOG upisan novi najbolji krug 41.93 s")

s = open("VEZE_SVI_SEGMENTI.md", encoding="utf-8").read()
if oznaka in s:
    print("VEZE vec ima krug 41, ne upisujem dvaput")
else:
    segment = (
        "## Novi najbolji krug 9 od 9, 41.93 s\n\n"
        "- poslije tri ubrzanja na 4 toka: baze JSON, "
        "mozak 25.77 na 12.53 s, struktura 21.35 na "
        "11.15 s, krug 69.4 na 41.93 s\n"
        "- proslo 9 od 9, palo 0, puls celije 2.8 s, "
        "najzdravija 50, najveca greska 112, v196 "
        "0.13 s, git 0 0, commit 180f9b8, manifest 431\n"
        "- prijasnji najbolji 69.4 s, 75.66 s i "
        "96.38 s ostaju u historiji, tag manifest-418 "
        "cuva trenutak 418 na f76005c\n"
        "- Istina suma: od 650.93 s do 41.93 s, isti "
        "brojevi, svih 156 ostaje, nista prekriveno "
        "ni prekrizeno, qp = 1\n\n"
    )
    meta = "## Komanda koja sve veže"
    assert meta in s, "nema Komande u VEZE"
    s = s.replace(meta, segment + meta, 1)
    open("VEZE_SVI_SEGMENTI.md", "w", encoding="utf-8").write(s)
    print("VEZE upisan segment novi najbolji krug 41.93 s")

print("qp = 1")