# ALAT 2 ADI MANIFEST qp = 1
# Lokalno, bez JOB, bez RU.
import hashlib
import pathlib

qp = 1
print("qp =", qp)
print("ALAT 2 ADI MANIFEST")

linije = []
linije.append("# MANIFEST 418")
linije.append("")
linije.append("qp = 1")
linije.append("")
linije.append("Popis py md txt fajlova sa velicinom i SHA-256, 2026-12-30.")
linije.append("JSON i CSV se broje, ne hashiraju, da manifest ostane brz.")
linije.append("")

ukupno = 0
for uzorak in ("*.py", "*.md", "*.txt"):
    fajlovi = sorted(pathlib.Path(".").glob(uzorak))
    linije.append("## " + uzorak + " " + str(len(fajlovi)))
    linije.append("")
    for p in fajlovi:
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        linije.append("- " + p.name + " " + str(p.stat().st_size) + " B " + h)
        ukupno += 1
    linije.append("")

for uzorak in ("*.json", "*.csv", "*.jpg", "*.png"):
    broj = len(list(pathlib.Path(".").glob(uzorak)))
    linije.append("- " + uzorak + " broj: " + str(broj))
    print(uzorak, broj)

pathlib.Path("MANIFEST_418.md").write_text("\n".join(linije) + "\n", encoding="utf-8")
print("fajlova u manifestu:", ukupno)
print("MANIFEST_418.md napravljen")