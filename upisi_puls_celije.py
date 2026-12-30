# UPISI PULS CELIJE qp = 1
from pathlib import Path

qp = 1
print("qp =", qp)

p = Path("VEZE_SVI_SEGMENTI.md")
t = p.read_text(encoding="utf-8")
sidro = "- Istina suma:"
dodatak = (
    "- Puls ćelije, puls_celije.py: 11 otkucaja, dendrit "
    "prima 0: 78, ćelija okida 1: 78, vaga 78|0|78, snaga "
    "0101 74.2412, 1010 74.6592, razlika 0.4180, ćelija 115 "
    "stanje 1 pa 0, greška 0.0476, centar True.\n"
)
print("sidro nadjeno", t.count(sidro))
assert t.count(sidro) == 1
if "Puls ćelije, puls_celije.py" in t:
    print("VEZE vec upisano")
else:
    t = t.replace(sidro, dodatak + sidro)
    p.write_text(t, encoding="utf-8")
    print("VEZE upisano")

a = Path("ALATI.md")
s = a.read_text(encoding="utf-8")
if "puls_celije.py" in s:
    print("ALATI vec upisano")
else:
    s = s.rstrip() + (
        "\n- puls_celije.py, dendrit 0 ćelija 1 akson 1, "
        "156 ćelija, qp = 1\n"
    )
    a.write_text(s, encoding="utf-8")
    print("ALATI upisano")

print("qp = 1")