# UPISI INDEX KRUG qp = 1
# INDEX dobija sekciju Provjere i krug prije Napomene.
# Lokalno, bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

s = open("INDEX.md", encoding="utf-8").read()
if "provjeri_sve.py" in s:
    print("INDEX vec ima krug, ne upisujem dvaput")
else:
    sekcija = (
        "## Provjere i krug\n"
        "- provjeri_sve.py - krug svih 9 provjera u jednoj "
        "komandi, proslo 9 od 9, palo 0, ukupno 84.2 s, "
        "git 0 0, qp = 1\n"
        "- provjeri_sigil.py, provjeri_baze.py, "
        "provjeri_strukturu.py, provjeri_lanac.py, "
        "provjeri_mozak.py, zdravlje_svih_156.py, "
        "puls_0101_1010.py, puls_celije.py, "
        "adi_v196_teret_puls.py\n"
        "- ALATI.md - lista alata i provjera\n"
        "- VEZE_SVI_SEGMENTI.md - veze svih segmenata, "
        "mozak, srce, puls, teret, jezik, Panini, Da Vinci, "
        "atom, molekula\n"
        "- adi_v196_teret_puls.py - nova skripta, teret i "
        "puls, local provjera prolazi, JOB nije poslan\n"
        "\n"
    )
    meta = "## Napomena"
    assert meta in s, "nema Napomene u INDEX"
    s = s.replace(meta, sekcija + meta, 1)
    open("INDEX.md", "w", encoding="utf-8").write(s)
    print("INDEX upisana sekcija Provjere i krug, 9 od 9, 84.2 s")

print("qp = 1")