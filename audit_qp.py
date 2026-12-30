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
    nadjeno = re.findall(r"\bqp\b", tekst)
    if nadjeno:
        fajlova += 1
        ukupno += len(nadjeno)
    for linija in tekst.splitlines():
        if re.search(r"^\s*qp\s*=", linija):
            dodjela += 1
        elif re.search(r"\bqp\b", linija):
            ostalo += 1

print("qp = 1")
print("fajlova sa qp:", fajlova)
print("ukupno qp rijeci:", ukupno)
print("linija qp = dodjela:", dodjela)
print("ostalih linija sa qp:", ostalo)