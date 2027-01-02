import pathlib
import re

sum_veliko = 0
sum_fajlova = []
sum_malo_funkcija = 0
suma = 0
shum_veliko = 0
shum_malo = 0
shum_fajlova = []

for p in sorted(pathlib.Path(".").glob("*.py")):
    if p.name.startswith("audit_") or p.name.startswith("popravi_"):
        continue
    tekst = p.read_text(encoding="utf-8", errors="ignore")
    a = len(re.findall(r"\bSUM\b", tekst))
    if a:
        sum_veliko += a
        sum_fajlova.append((p.name, a))
    sum_malo_funkcija += len(re.findall(r"\bsum\s*\(", tekst))
    suma += len(re.findall(r"\bSUMA\b", tekst))
    b = len(re.findall(r"ŠUM", tekst))
    c = len(re.findall(r"šum", tekst))
    if b or c:
        shum_fajlova.append((p.name, b, c))
    shum_veliko += b
    shum_malo += c

print("qp = 1")
print("SUM veliko rijec:", sum_veliko, "u fajlova:", len(sum_fajlova))
for ime, broj in sum_fajlova:
    print("SUM", ime, broj)
print("sum( funkcija malo:", sum_malo_funkcija)
print("SUMA rijec:", suma)
print("SHUM veliko sa kvacicom:", shum_veliko)
print("shum malo sa kvacicom:", shum_malo)
for ime, b, c in shum_fajlova:
    print("SHUM", ime, b, c)