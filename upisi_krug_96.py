# UPISI KRUG 96 qp = 1
# Najnoviji krug 9 od 9, 96.38 s u CHANGELOG i VEZE.
# Najbolji 75.66 s ostaje na vratima. Bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

oznaka = "najnoviji krug 9 od 9, 96.38 s"

s = open("CHANGELOG.md", encoding="utf-8").read()
if oznaka in s:
    print("CHANGELOG vec ima krug 96, ne upisujem dvaput")
else:
    upis = (
        "- provjeri_sve.py najnoviji krug 9 od 9, 96.38 s, "
        "palo 0, manifest 415 sigil OK 415, baze 26.79 s "
        "PY 360 JSON 170 SUM 324 SUM sa kvacicom 201 "
        "fajlova u gitu 637, lanac 0.17 s, puls celije "
        "2.99 s, v196 0.16 s, git 0 0, commit 90433e4, "
        "najbolji krug ostaje 75.66 s, nista prekriveno "
        "ni prekrizeno, qp = 1\n"
    )
    meta = "## 2026-12-30\n"
    assert meta in s, "nema datuma u CHANGELOG"
    s = s.replace(meta, meta + upis, 1)
    open("CHANGELOG.md", "w", encoding="utf-8").write(s)
    print("CHANGELOG upisan najnoviji krug 9 od 9, 96.38 s")

s = open("VEZE_SVI_SEGMENTI.md", encoding="utf-8").read()
if oznaka in s:
    print("VEZE vec ima krug 96, ne upisujem dvaput")
else:
    segment = (
        "## Najnoviji krug 9 od 9, 96.38 s\n\n"
        "- poslije Napomene istine, korijen 633, backup "
        "12 / 33 / 4435, token uklonjen broj 0, rupe "
        "178-183, 185-187, 191, krug opet 9 od 9, palo 0\n"
        "- ukupno 96.38 s, JSON baza 22.92 s nosi teret, "
        "najbolji krug ostaje 75.66 s na vratima\n"
        "- manifest 415, sigil OK 415, PY 360 losa "
        "sintaksa 0, SUM 324, SUM sa kvacicom 201, "
        "fajlova u gitu 637, nepostojeci 0\n"
        "- puls celije 2.99 s, najzdravija 50, najveca "
        "greska 112, v196 0.16 s, git 0 0, commit 90433e4\n"
        "- Istina suma: najnovije i najbolje oboje stoji, "
        "svih 156 ostaje, nista prekriveno ni prekrizeno, "
        "qp = 1\n\n"
    )
    meta = "## Komanda koja sve veže"
    assert meta in s, "nema Komande u VEZE"
    s = s.replace(meta, segment + meta, 1)
    open("VEZE_SVI_SEGMENTI.md", "w", encoding="utf-8").write(s)
    print("VEZE upisan segment najnoviji krug 9 od 9, 96.38 s")

print("qp = 1")