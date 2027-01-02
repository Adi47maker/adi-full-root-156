import pathlib
import re

backup_fajlova = 0
backup_qp = 0
pravi_fajlova = 0
pravi_qp = 0
pravi_imena = []

for p in sorted(pathlib.Path(".").glob("*.py")):
    if p.name.startswith("audit_") or p.name.startswith("popravi_"):
        continue
    tekst = p.read_text(encoding="utf-8", errors="ignore")
    broj = len(re.findall(r"\bqp\b", tekst))
    if broj == 0:
        continue
    if "backup" in p.name.lower():
        backup_fajlova += 1
        backup_qp += broj
    else:
        pravi_fajlova += 1
        pravi_qp += broj
        pravi_imena.append((p.name, broj))

print("qp = 1")
print("backup fajlova sa qp:", backup_fajlova, "qp rijeci:", backup_qp)
print("pravih fajlova sa qp:", pravi_fajlova, "qp rijeci:", pravi_qp)
for ime, broj in pravi_imena:
    print(ime, broj)