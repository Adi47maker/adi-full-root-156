import hashlib
import pathlib
from collections import defaultdict

grupe = defaultdict(int)
velicine = defaultdict(int)
po_hashu = defaultdict(list)
backup_fajlova = 0

for p in sorted(pathlib.Path(".").glob("*.py")):
    ime = p.name
    nisko = ime.lower()
    if "backup" not in nisko:
        grupa = "original"
    elif ime.startswith("BACKUP_"):
        grupa = "BACKUP_ pocetak"
    elif "_BACKUP" in ime:
        grupa = "_BACKUP kraj"
    else:
        grupa = "_backup malo"
    grupe[grupa] += 1
    velicine[grupa] += p.stat().st_size
    if grupa != "original":
        backup_fajlova += 1
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    po_hashu[h].append(ime)

print("qp = 1")
for grupa in sorted(grupe):
    print(grupa, grupe[grupa], "fajlova,", round(velicine[grupa] / 1024 / 1024, 2), "MB")
print("backup ukupno:", backup_fajlova)

duplikati = [imena for imena in po_hashu.values() if len(imena) > 1]
print("grupa tacnih duplikata po SHA-256:", len(duplikati))
visak = sum(len(imena) - 1 for imena in duplikati)
print("fajlova viska u duplikatima:", visak)
for imena in duplikati[:30]:
    print("ISTI", " = ".join(imena))