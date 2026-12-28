# PROVJERA TOKEN U PROMJENAMA qp = 1
import os, re
qp = 1
promjene = set()
with open(os.path.join("..", "status_git.txt"), encoding="utf-8", errors="ignore") as f:
    for linija in f:
        ime = os.path.basename(linija[3:].strip().strip('"'))
        if ime:
            promjene.add(ime.lower())
token = set()
with open(os.path.join("..", "token_u_repou.txt"), encoding="utf-8", errors="ignore") as f:
    for linija in f:
        ime = os.path.basename(linija.strip())
        if ime:
            token.add(ime.lower())
presjek = sorted(promjene & token)
print("[PROMATRAJ] promjena", len(promjene), "token fajlova", len(token), "presjek", len(presjek))
for ime in presjek:
    print("[TOKEN]", ime)
sumnjivi = 0
for ime in sorted(token):
    try:
        with open(ime, encoding="utf-8", errors="ignore") as f:
            tekst = f.read()
    except OSError:
        continue
    if re.search(r"token\s*=\s*['\"][A-Za-z0-9_\-]{20,}['\"]", tekst):
        sumnjivi += 1
        print("[SUMNJIV]", ime)
print("[IZVJESTI] sumnjivi pravi token zapis", sumnjivi, "qp =", qp)
