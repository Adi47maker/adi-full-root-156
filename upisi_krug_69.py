# UPISI KRUG 69 qp = 1
# Novi najbolji krug 9 od 9, 69.4 s na vrata i u historiju.
# Prijasnji najbolji 75.66 s ostaje zapisan. Bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

for fajl in ("README.md", "ALATI.md", "INDEX.md"):
    s = open(fajl, encoding="utf-8").read()
    if "69.4" in s:
        print(fajl, "vec ima 69.4, ne diram")
    elif "75.66" in s:
        n = s.count("75.66")
        s = s.replace("75.66", "69.4")
        open(fajl, "w", encoding="utf-8").write(s)
        print(fajl, "vrata 75.66 -> 69.4, zamjena:", n)
    else:
        print(fajl, "nema 75.66, ne diram")

oznaka = "novi najbolji krug 9 od 9, 69.4 s"
s = open("CHANGELOG.md", encoding="utf-8").read()
if oznaka in s:
    print("CHANGELOG vec ima krug 69, ne upisujem dvaput")
else:
    upis = (
        "- provjeri_sve.py novi najbolji krug 9 od 9, "
        "69.4 s, palo 0, poslije JSON na 4 toka, baze "
        "11.8 s, puls celije 2.79 s, v196 0.12 s, git "
        "0 0, commit 20f516a, manifest 422, prijasnji "
        "najbolji 75.66 s ostaje u historiji, nista "
        "prekriveno ni prekrizeno, qp = 1\n"
    )
    meta = "## 2026-12-30\n"
    assert meta in s, "nema datuma u CHANGELOG"
    s = s.replace(meta, meta + upis, 1)
    open("CHANGELOG.md", "w", encoding="utf-8").write(s)
    print("CHANGELOG upisan novi najbolji krug 69.4 s")

s = open("VEZE_SVI_SEGMENTI.md", encoding="utf-8").read()
if oznaka in s:
    print("VEZE vec ima krug 69, ne upisujem dvaput")
else:
    segment = (
        "## Novi najbolji krug 9 od 9, 69.4 s\n\n"
        "- poslije JSON na 4 toka i zastite main(), "
        "baze 26.46 na 11.8 s, krug 96.38 na 69.4 s\n"
        "- proslo 9 od 9, palo 0, puls celije 2.79 s, "
        "najzdravija 50, najveca greska 112, v196 "
        "0.12 s, git 0 0, commit 20f516a, manifest 422\n"
        "- prijasnji najbolji 75.66 s ostaje u "
        "historiji, tag manifest-418 cuva trenutak "
        "418 na f76005c\n"
        "- Istina suma: brze baze, isti brojevi, svih "
        "156 ostaje, nista prekriveno ni prekrizeno, "
        "qp = 1\n\n"
    )
    meta = "## Komanda koja sve veže"
    assert meta in s, "nema Komande u VEZE"
    s = s.replace(meta, segment + meta, 1)
    open("VEZE_SVI_SEGMENTI.md", "w", encoding="utf-8").write(s)
    print("VEZE upisan segment novi najbolji krug 69.4 s")

print("qp = 1")