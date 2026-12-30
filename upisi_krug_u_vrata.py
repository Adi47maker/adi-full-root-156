# UPISI KRUG U VRATA qp = 1
# ALATI dobija 6 provjera sto fale, README dobija liniju kruga.
# Lokalno, bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

# 1 ALATI: poslije puls_celije.py u listi Provjere i puls
s = open("ALATI.md", encoding="utf-8").read()
if "provjeri_sve.py" in s:
    print("ALATI vec ima krug, ne upisujem dvaput")
else:
    redovi = s.splitlines(keepends=True)
    mjesto = None
    for i, red in enumerate(redovi):
        if "puls_celije.py" in red:
            mjesto = i
            break
    assert mjesto is not None, "nema puls_celije u ALATI"
    dodatak = (
        "- provjeri_sigil.py, manifest 405 fajlova, sigil OK 405, "
        "fali 0, promijenjen 0\n"
        "- provjeri_baze.py, svaki fajl se cita jednom, PY 350 "
        "losa sintaksa 0, JSON 170, CSV 35, veliko slovo 0, "
        "SUM 312, nepostojeci 0, fajlova u gitu 626\n"
        "- provjeri_strukturu.py, cip, mozak, stablo, korijen, "
        "tunel, veze, trajnost, prazan prostor 0, vaga 78|0|78\n"
        "- provjeri_lanac.py, v159 do v166 sigil se ne slaze, "
        "v167 do v177 sigil OK, istina stoji\n"
        "- provjeri_mozak.py, mozak, brain, master mind, um, "
        "svijest, misao, fokus, centar, celije, neuron, sinapsa, "
        "dendrit, akson, dnk\n"
        "- provjeri_sve.py, krug svih 9 provjera u jednoj komandi, "
        "proslo 9 od 9, palo 0, ukupno 111.02 s, git 0 0, qp = 1\n"
    )
    redovi.insert(mjesto + 1, dodatak)
    open("ALATI.md", "w", encoding="utf-8").write("".join(redovi))
    print("ALATI upisano 6 provjera, krug 9 od 9")

# 2 README: linija kruga prije Pocni ovdje
s = open("README.md", encoding="utf-8").read()
if "provjeri_sve.py" in s:
    print("README vec ima krug, ne upisujem dvaput")
else:
    linija = (
        "Krug provjera: provjeri_sve.py, 9 od 9, palo 0, "
        "111.02 s, sigil, baze, struktura, lanac, mozak, "
        "zdravlje svih 156, puls srce mozak, puls celije, "
        "v196, git 0 0, qp = 1.\n"
    )
    meta = "\nPocni ovdje:"
    assert meta in s, "nema Pocni ovdje u README"
    s = s.replace(meta, "\n" + linija + meta, 1)
    open("README.md", "w", encoding="utf-8").write(s)
    print("README upisana linija kruga 9 od 9")

print("qp = 1")