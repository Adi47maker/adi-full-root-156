# UPISI KRUG 84 qp = 1
# Krug 9 od 9, 84.2 s u CHANGELOG i VEZE,
# README i ALATI sa 111.02 na 84.2.
# Lokalno, bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

oznaka = "krug 9 od 9, 84.2 s"

# 1 CHANGELOG: ispod ## 2026-12-30, najnovije gore
s = open("CHANGELOG.md", encoding="utf-8").read()
if oznaka in s:
    print("CHANGELOG vec ima krug 84, ne upisujem dvaput")
else:
    upis = (
        "- provjeri_sve.py krug 9 od 9, 84.2 s, palo 0: "
        "mozak brza bajt verzija 26.53 s, struktura brza "
        "bajt verzija 23.98 s, puls celije 2.84 s, v196 "
        "0.15 s, git 0 0, commit 14bdac9, prije 111.02 s, "
        "378.99 s i 650.93 s, nista prekriveno ni "
        "prekrizeno, qp = 1\n"
    )
    meta = "## 2026-12-30\n"
    assert meta in s, "nema datuma u CHANGELOG"
    s = s.replace(meta, meta + upis, 1)
    open("CHANGELOG.md", "w", encoding="utf-8").write(s)
    print("CHANGELOG upisan krug 9 od 9, 84.2 s")

# 2 VEZE: novi segment prije Komande koja sve veze
s = open("VEZE_SVI_SEGMENTI.md", encoding="utf-8").read()
if oznaka in s:
    print("VEZE vec ima krug 84, ne upisujem dvaput")
else:
    segment = (
        "## Krug 9 od 9, 84.2 s\n\n"
        "- mozak i struktura citaju fajlove kao bajtovi, "
        "mozak 26.53 s prije 44.08 s, struktura 23.98 s "
        "prije 37.4 s, isti nacin brojanja, brojevi rastu "
        "od novih veza\n"
        "- krug ukupno 84.2 s, palo 0, prije 111.02 s, "
        "378.99 s i 650.93 s\n"
        "- puls celije 2.84 s, dendrit 0, celija 1, akson 1, "
        "srce 0101/1010, najveca greska 112: 0.5102, "
        "najzdravija 50: 0.00452\n"
        "- v196 0.15 s, SEGMENTI OK, 11 komandi OK, "
        "git 0 0, zadnji commit 14bdac9\n"
        "- Istina suma: brzina bez gubitka broja, svih 156 "
        "ostaje, nista prekriveno ni prekrizeno, qp = 1\n\n"
    )
    meta = "## Komanda koja sve veže"
    assert meta in s, "nema Komande u VEZE"
    s = s.replace(meta, segment + meta, 1)
    open("VEZE_SVI_SEGMENTI.md", "w", encoding="utf-8").write(s)
    print("VEZE upisan segment krug 9 od 9, 84.2 s")

# 3 README i ALATI: trenutno vrijeme kruga 111.02 -> 84.2
for dok in ("README.md", "ALATI.md"):
    s = open(dok, encoding="utf-8").read()
    if "111.02" in s:
        s = s.replace("111.02", "84.2")
        open(dok, "w", encoding="utf-8").write(s)
        print(dok, "nadogradjen na 84.2 s")
    else:
        print(dok, "nema 111.02, ne diram")

print("qp = 1")