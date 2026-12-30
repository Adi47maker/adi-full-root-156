# PROVJERI BAZE qp = 1
# Lokalno, bez JOB, bez RU. Nista ne mijenja, samo cita.
import csv
import json
import re
import subprocess

qp = 1
print("qp =", qp)
print("PROVJERI BAZE")

u_gitu = subprocess.check_output(
    ["git", "ls-files"], text=True, encoding="utf-8"
).splitlines()
u_gitu_set = set(u_gitu)

# 1 sintaksa py
py = [f for f in u_gitu if f.endswith(".py")]
lose_py = []
for f in py:
    try:
        compile(open(f, encoding="utf-8", errors="strict").read(), f, "exec")
    except Exception as e:
        lose_py.append((f, type(e).__name__, str(e)[:80]))
print("PY ukupno:", len(py), "losa sintaksa:", len(lose_py))
for x in lose_py[:20]:
    print("  PY", x)

# 2 json baza
js = [f for f in u_gitu if f.endswith(".json")]
lose_js = []
for f in js:
    try:
        json.load(open(f, encoding="utf-8"))
    except Exception as e:
        lose_js.append((f, str(e)[:80]))
print("JSON ukupno:", len(js), "ne ucitava se:", len(lose_js))
for x in lose_js[:20]:
    print("  JSON", x)

# 3 csv baza
cs = [f for f in u_gitu if f.endswith(".csv")]
lose_cs, prazni_cs = [], []
for f in cs:
    try:
        redovi = list(csv.reader(open(f, encoding="utf-8", newline="")))
        if len(redovi) < 2:
            prazni_cs.append((f, len(redovi)))
    except Exception as e:
        lose_cs.append((f, str(e)[:80]))
print("CSV ukupno:", len(cs), "ne cita se:", len(lose_cs), "manje od 2 reda:", len(prazni_cs))
for x in lose_cs[:20]:
    print("  CSV", x)
for x in prazni_cs[:20]:
    print("  CSV PRAZAN", x)

# 4 veliko slovo i SUM i SUM sa kvacicama
znak = chr(81) + chr(80)
tekst = [f for f in u_gitu if f.rsplit(".", 1)[-1] in ("py", "md", "txt")]
veliko, sum_broj, sum_s_broj = [], 0, 0
for f in tekst:
    s = open(f, encoding="utf-8", errors="ignore").read()
    if znak in s:
        veliko.append(f)
    sum_broj += len(re.findall(r"\bSUM\b", s))
    sum_s_broj += len(re.findall(r"\bŠUM\b", s))
print("veliko slovo u fajlova:", len(veliko))
for f in veliko[:20]:
    print("  VELIKO", f)
print("SUM pojava:", sum_broj, "SUM sa kvacicama pojava:", sum_s_broj)

# 5 dokumenti pokazuju li na nepostojeci fajl
obrazac = re.compile(r"[A-Za-z0-9_.\-]+\.(?:py|md|txt|json|csv|html)")
for dok in ("INDEX.md", "CHANGELOG.md", "ALATI.md", "README.md"):
    try:
        s = open(dok, encoding="utf-8").read()
    except OSError:
        print(dok, "NEMA")
        continue
    imena = set(obrazac.findall(s))
    fali = sorted(i for i in imena if i not in u_gitu_set)
    print(dok, "imena:", len(imena), "nepostojeci:", len(fali))
    for f in fali[:20]:
        print("  FALI U", dok, f)

# 6 brojevi svih baza
for nastavak in ("py", "json", "csv", "md", "txt", "jpg", "png", "html"):
    broj = len([f for f in u_gitu if f.endswith("." + nastavak)])
    print("*." + nastavak, broj)
print("fajlova u gitu ukupno:", len(u_gitu))
print("qp = 1")