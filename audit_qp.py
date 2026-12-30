import pathlib
import re

ukupno = 0
dodjela = 0
ostalo = 0
fajlova = 0

for p in sorted(pathlib.Path(".").glob("*.py")):
    if p.name in ("audit_skripte.py", "audit_qp.py"):
        continue
    tekst = p.read_text(encoding="utf-8", errors="ignore")
    nadjeno = re.findall(r"\bQP\b", tekst)
    if nadjeno:
        fajlova += 1
        ukupno += len(nadjeno)
    for linija in tekst.splitlines():
        if re.search(r"^\s*QP\s*=", linija):
            dodjela += 1
        elif re.search(r"\bQP\b", linija):
            ostalo += 1

print("qp = 1")
print("fajlova sa QP:", fajlova)
print("ukupno QP rijeci:", ukupno)
print("linija QP = dodjela:", dodjela)
print("ostalih linija sa QP:", ostalo)