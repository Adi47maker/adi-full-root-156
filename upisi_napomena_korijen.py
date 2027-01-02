# UPISI NAPOMENA KORIJEN qp = 1
# Napomena u INDEX dobija danasnje brojeve korijena.
# Lokalno, bez JOB, bez RU.
import sys

sys.stdout.reconfigure(encoding="utf-8")
qp = 1
print("qp =", qp)

s = open("INDEX.md", encoding="utf-8").read()
staro = ("Korijen ima 765 fajlova: 400 PY, 239 JSON, "
         "66 CSV, 32 TXT, 13 MD, 13 slika i video.")
novo = ("Korijen ima 633 fajla: 356 PY, 170 JSON, "
        "35 CSV, 33 TXT, 23 MD, 13 slika i video, "
        "1 HTML. Izmjereno 2026-12-30, qp = 1.")
if novo in s:
    print("INDEX vec ima nove brojeve, ne upisujem dvaput")
elif staro in s:
    s = s.replace(staro, novo, 1)
    open("INDEX.md", "w", encoding="utf-8").write(s)
    print("INDEX Napomena nadogradjena: 633 fajla, 356 PY, "
          "170 JSON, 35 CSV, 33 TXT, 23 MD")
else:
    print("stari red nije nadjen slovo po slovo, ne diram")
    for red in s.splitlines():
        if "765" in red:
            print("  NADJENO:", red)

print("qp = 1")