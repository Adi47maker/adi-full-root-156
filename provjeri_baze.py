# PROVJERI BAZE qp = 1
# Sintaksa PY, JSON baza, CSV baza, veliko slovo, SUM i SUM
# sa kvacicama, dokumenti, brojevi svih baza.
# Svaki fajl se cita jednom. Lokalno, bez JOB, bez RU.
import csv
import io
import json
import re
import subprocess
import sys
import time
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")

qp = 1
pocetak_sve = time.time()
print("qp =", qp)
print("PROVJERI BAZE")

u_gitu = subprocess.check_output(
    ["git", "ls-files"], text=True, encoding="utf-8"
).splitlines()
u_gitu_set = set(u_gitu)

# jedno citanje svih tekst fajlova
pocetak = time.time()
sadrzaj = {}
for f in u_gitu:
    if f.rsplit(".", 1)[-1] in ("py", "md", "txt", "json", "csv", "html"):
        sadrzaj[f] = open(
            f, encoding="utf-8", errors="ignore").read()
print("citanje fajlova", len(sadrzaj),
      "trajanje", round(time.time() - pocetak, 2), "s")

# 1 sintaksa py
pocetak = time.time()
py = [f for f in u_gitu if f.endswith(".py")]
lose_py = []
for f in py:
    try:
        compile(sadrzaj[f], f, "exec")
    except Exception as e:
        lose_py.append((f, type(e).__name__, str(e)[:80]))
print("PY ukupno:", len(py), "losa sintaksa:", len(lose_py),
      "trajanje", round(time.time() - pocetak, 2), "s")
for x in lose_py[:20]:
    print("  PY", x)

# 2 json baza
pocetak = time.time()
js = [f for f in u_gitu if f.endswith(".json")]
lose_js = []
for f in js:
    try:
        json.loads(sadrzaj[f])
    except Exception as e:
        lose_js.append((f, str(e)[:80]))
print("JSON ukupno:", len(js), "ne ucitava se:", len(lose_js),
      "trajanje", round(time.time() - pocetak, 2), "s")
for x in lose_js[:20]:
    print("  JSON", x)

# 3 csv baza
pocetak = time.time()
cs = [f for f in u_gitu if f.endswith(".csv")]
lose_cs, prazni_cs = [], []
for f in cs:
    try:
        redovi = list(csv.reader(io.StringIO(sadrzaj[f])))
        if len(redovi) < 2:
            prazni_cs.append((f, len(redovi)))
    except Exception as e:
        lose_cs.append((f, str(e)[:80]))
print("CSV ukupno:", len(cs), "ne cita se:", len(lose_cs),
      "manje od 2 reda:", len(prazni_cs),
      "trajanje", round(time.time() - pocetak, 2), "s")
for x in lose_cs[:20]:
    print("  CSV", x)
for x in prazni_cs[:20]:
    print("  CSV PRAZAN", x)

# 4 veliko slovo i SUM i SUM sa kvacicama
pocetak = time.time()
znak = chr(81) + chr(80)
tekst = [f for f in u_gitu
         if f.rsplit(".", 1)[-1] in ("py", "md", "txt")]
veliko, sum_broj, sum_s_broj = [], 0, 0
sum_uzorak = re.compile(r"\bSUM\b")
sum_s_uzorak = re.compile(r"\bŠUM\b")
for f in tekst:
    s = sadrzaj[f]
    if znak in s:
        veliko.append(f)
    sum_broj += len(sum_uzorak.findall(s))
    sum_s_broj += len(sum_s_uzorak.findall(s))
print("veliko slovo u fajlova:", len(veliko),
      "trajanje", round(time.time() - pocetak, 2), "s")
for f in veliko[:20]:
    print("  VELIKO", f)
print("SUM pojava:", sum_broj, "ŠUM pojava:", sum_s_broj)

# 5 dokumenti pokazuju li na nepostojeci fajl
pocetak = time.time()
obrazac = re.compile(r"[A-Za-z0-9_.\-]+\.(?:py|md|txt|json|csv|html)")
for dok in ("INDEX.md", "CHANGELOG.md", "ALATI.md", "README.md"):
    if dok not in sadrzaj:
        print(dok, "NEMA")
        continue
    imena = set(obrazac.findall(sadrzaj[dok]))
    fali = sorted(i for i in imena if i not in u_gitu_set)
    print(dok, "imena:", len(imena), "nepostojeci:", len(fali))
    for f in fali[:20]:
        print("  FALI U", dok, f)
print("dokumenti trajanje", round(time.time() - pocetak, 2), "s")

# 6 brojevi svih baza
brojac = Counter(f.rsplit(".", 1)[-1] for f in u_gitu if "." in f)
for nastavak in ("py", "json", "csv", "md", "txt", "jpg", "png", "html"):
    print("*." + nastavak, brojac.get(nastavak, 0))
print("fajlova u gitu ukupno:", len(u_gitu))
print("ukupno trajanje", round(time.time() - pocetak_sve, 2), "s")
print("qp = 1")