# UPISI TOKEN ISTINA qp = 1
# Napomena u INDEX dobija istinu o tokenu.
# Tajna se ne ispisuje. Lokalno, bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

s = open("INDEX.md", encoding="utf-8").read()
staro = "Token nije upisan u kod, provjereno 2026-12-30."
novo = ("Token je bio upisan u adi_v194.py red 10, "
        "duzine 44, uklonjen 2026-12-30, sada iz okoline "
        "IBM_QUANTUM_TOKEN, broj dodjela tokena u kodu 0, "
        "stari token se opoziva na 【entity-IBM¦canonical_name=IBM】 strani, qp = 1.")
if novo in s:
    print("INDEX vec ima token istinu, ne upisujem dvaput")
elif staro in s:
    s = s.replace(staro, novo, 1)
    open("INDEX.md", "w", encoding="utf-8").write(s)
    print("INDEX Napomena token nadogradjena: bio u "
          "adi_v194 red 10, uklonjen, sada iz okoline, broj 0")
else:
    print("stari token red nije nadjen slovo po slovo, ne diram")
    for red in s.splitlines():
        if "Token" in red:
            print("  NADJENO:", red)

print("qp = 1")