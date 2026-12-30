# PROVJERI STRUKTURU qp = 1
# Cipovi, mozak, stabla, korijen, tuneli, veze, trajnost,
# istrajnost, prazan prostor, 0 na svom mjestu.
# Jedan prolaz kroz fajlove, svi pojmovi odjednom.
# Lokalno, bez JOB, bez RU. Nista ne mijenja, samo cita.
import os
import re
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")

qp = 1
pocetak = time.time()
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
    "ćelija", "celija", "ćelije", "celije", "cell",
    "neuron", "neuroni", "sinapsa", "sinapse", "synapse",
    "dendrit", "akson", "axon", "dnk", "dna",   
]

tekst_fajlovi = [
    f for f in u_gitu
    if f.rsplit(".", 1)[-1] in ("py", "md", "txt", "json", "csv", "html")
]

# najduzi pojam prvi, da istrajnost ne pojede trajnost
uzorak = re.compile(
    "|".join(re.escape(p) for p in sorted(pojmovi, key=len, reverse=True))
)

pojava = {p: 0 for p in pojmovi}
fajlova = {p: 0 for p in pojmovi}
samo_razmaci = []

for f in tekst_fajlovi:
    sadrzaj = open(f, encoding="utf-8", errors="ignore").read().lower()
    if sadrzaj.strip() == "":
        samo_razmaci.append(f)
    nadjeno_u_fajlu = set()
    for pogodak in uzorak.finditer(sadrzaj):
        pojam = pogodak.group(0)
        pojava[pojam] += 1
        nadjeno_u_fajlu.add(pojam)
    # istrajnost u sebi nosi trajnost, istina se vraca
    if "istrajnost" in nadjeno_u_fajlu:
        nadjeno_u_fajlu.add("trajnost")
    for pojam in nadjeno_u_fajlu:
        fajlova[pojam] += 1

pojava["trajnost"] += pojava["istrajnost"]

for pojam in pojmovi:
    print(f"{pojam}: fajlova {fajlova[pojam]}, pojava {pojava[pojam]}")

print()
print("PRAZAN PROSTOR")
prazni = [f for f in u_gitu if os.path.getsize(f) == 0]
print("fajlova velicine 0 B:", len(prazni))
for f in prazni:
    print("  PRAZAN", f)
print("fajlova samo razmaci:", len(samo_razmaci))
for f in samo_razmaci:
    print("  SAMO RAZMACI", f)

print()
print("0 NA SVOM MJESTU")
print("qp =", qp)
print("110100010 =", int("110100010", 2))
print("vaga 78|0|78, lijevo 78, centar 0, desno 78, ukupno", 78 + 78)
uzorak0101 = "0101" * 39
print("uzorak 0101 duzina", len(uzorak0101),
      "nula", uzorak0101.count("0"),
      "jedinica", uzorak0101.count("1"))
print("centar 77/78 u uzorku:", uzorak0101[77], uzorak0101[78])
print("trajanje", round(time.time() - pocetak, 2), "s")
print("qp = 1")