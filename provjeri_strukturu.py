# PROVJERI STRUKTURU qp = 1
# Cipovi, mozak, stabla, korijen, tuneli, veze, trajnost,
# istrajnost, prazan prostor, 0 na svom mjestu.
# Lokalno, bez JOB, bez RU. Nista ne mijenja, samo cita.
import os
import re
import subprocess

qp = 1
print("qp =", qp)
print("PROVJERI STRUKTURU")

u_gitu = subprocess.check_output(
    ["git", "ls-files"], text=True, encoding="utf-8"
).splitlines()

pojmovi = [
    "cip", "čip", "mozak", "brain",
    "stablo", "stabla", "tree", "bfs",
    "korijen", "korjen", "root",
    "tunel", "tunnel",
    "veza", "veze", "coupling", "edge",
    "trajnost", "istrajnost", "durability", "persistence",
    "prazan", "prazno", "empty",
    "centar", "center",
    "vaga", "balans",
]

tekst_fajlovi = [
    f for f in u_gitu
    if f.rsplit(".", 1)[-1] in ("py", "md", "txt", "json", "csv", "html")
]

sadrzaji = {}
for f in tekst_fajlovi:
    sadrzaji[f] = open(f, encoding="utf-8", errors="ignore").read().lower()

for pojam in pojmovi:
    fajlova = [f for f, s in sadrzaji.items() if pojam in s]
    pojava = sum(s.count(pojam) for s in sadrzaji.values())
    print(f"{pojam}: fajlova {len(fajlova)}, pojava {pojava}")

print()
print("PRAZAN PROSTOR")
prazni = [f for f in u_gitu if os.path.getsize(f) == 0]
print("fajlova velicine 0 B:", len(prazni))
for f in prazni:
    print("  PRAZAN", f)

samo_razmaci = []
for f, s in sadrzaji.items():
    if s.strip() == "":
        samo_razmaci.append(f)
print("fajlova samo razmaci:", len(samo_razmaci))
for f in samo_razmaci:
    print("  SAMO RAZMACI", f)

print()
print("0 NA SVOM MJESTU")
print("qp =", qp)
print("110100010 =", int("110100010", 2))
print("vaga 78|0|78, lijevo 78, centar 0, desno 78, ukupno", 78 + 78)
uzorak = "0101" * 39
print("uzorak 0101 duzina", len(uzorak), "nula", uzorak.count("0"), "jedinica", uzorak.count("1"))
print("centar 77/78 u uzorku:", uzorak[77], uzorak[78])
print("qp = 1")