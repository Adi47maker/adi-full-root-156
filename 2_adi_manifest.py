# ALAT 2 ADI MANIFEST qp = 1
# Lokalno, bez JOB, bez RU.
import datetime
import hashlib
import pathlib
import subprocess

qp = 1
print("qp =", qp)
print("ALAT 2 ADI MANIFEST")

u_gitu = subprocess.check_output(
    ["git", "ls-files"], text=True, encoding="utf-8"
).splitlines()

danas = datetime.date.today().isoformat()
linije = []
linije.append("# MANIFEST 418")
linije.append("")
linije.append("qp = 1")
linije.append("")
linije.append(f"Popis py md txt fajlova sa velicinom i SHA-256, {danas}.")
linije.append("JSON i CSV se broje, ne hashiraju, da manifest ostane brz.")
linije.append("MANIFEST_418.md nema vlastiti sigil, jer se mijenja upisom.")
linije.append("")

ukupno = 0
for nastavak in ("py", "md", "txt"):
    fajlovi = sorted(
        f for f in u_gitu
        if f.endswith("." + nastavak) and f != "MANIFEST_418.md"
    )
    linije.append(f"## *.{nastavak} {len(fajlovi)}")
    linije.append("")
    for f in fajlovi:
        sadrzaj = pathlib.Path(f).read_bytes()
        h = hashlib.sha256(sadrzaj).hexdigest()
        linije.append(f"- {f} {len(sadrzaj)} B {h}")
        ukupno += 1
    linije.append("")

for nastavak in ("json", "csv", "jpg", "png", "html"):
    broj = len([f for f in u_gitu if f.endswith("." + nastavak)])
    linije.append(f"- *.{nastavak} broj: {broj}")
    print(f"*.{nastavak}", broj)

pathlib.Path("MANIFEST_418.md").write_text(
    "\n".join(linije) + "\n", encoding="utf-8"
)
print("fajlova u manifestu:", ukupno)
print("MANIFEST_418.md napravljen")