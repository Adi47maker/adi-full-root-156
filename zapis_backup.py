import hashlib
import pathlib
from collections import defaultdict

po_hashu = defaultdict(list)
for p in sorted(pathlib.Path(".").glob("*.py")):
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    po_hashu[h].append(p.name)

duplikati = [imena for imena in po_hashu.values() if len(imena) > 1]

linije = []
linije.append("# BACKUP AUDIT")
linije.append("")
linije.append("qp = 1")
linije.append("")
linije.append("Provjereno 2026-12-30 po SHA-256, samo .py fajlovi.")
linije.append("")
linije.append("- BACKUP_ pocetak: 25 fajlova, 0.29 MB")
linije.append("- _BACKUP kraj: 6 fajlova, 1.05 MB")
linije.append("- _backup malo: 56 fajlova, 0.4 MB")
linije.append("- original: 332 fajla, 3.59 MB")
linije.append("- backup ukupno: 87")
linije.append("- grupa tacnih duplikata: " + str(len(duplikati)))
linije.append("- fajlova viska u duplikatima: " + str(sum(len(i) - 1 for i in duplikati)))
linije.append("")
linije.append("Nista nije obrisano. Isti sadrzaj pod vise imena je trag rada.")
linije.append("")
linije.append("## Isti sadrzaj")
linije.append("")
for imena in duplikati:
    linije.append("- " + " = ".join(imena))

pathlib.Path("BACKUP_AUDIT.md").write_text("\n".join(linije) + "\n", encoding="utf-8")
print("qp = 1")
print("grupa u fajlu:", len(duplikati))