# PROVJERI SVE qp = 1
# Jedan prolaz kroz sve segmente: sigil, baze, struktura,
# lanac, mozak, zdravlje svih 156, puls srce mozak,
# adi_v196 teret puls local. Lokalno, bez JOB, bez RU.
import os
import subprocess
import sys
import time

os.environ["PYTHONIOENCODING"] = "utf-8"
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

qp = 1
print("qp =", qp)
print("PROVJERI SVE SEGMENTE")
print("vaga 78|0|78, puls 0101/1010, seed 418, 110100010 = 418")

provjere = [
    "provjeri_sigil.py",
    "provjeri_baze.py",
    "provjeri_strukturu.py",
    "provjeri_lanac.py",
    "provjeri_mozak.py",
    "zdravlje_svih_156.py",
    "puls_0101_1010.py",
    "puls_celije.py",
    "adi_v196_teret_puls.py",
]

pocetak_sve = time.time()
rezultati = []

for skripta in provjere:
    print()
    print("=" * 60)
    print("==", skripta)
    print("=" * 60)
    komanda = [sys.executable, skripta]
    if skripta == "adi_v196_teret_puls.py":
        komanda.append("--local")
    pocetak = time.time()
    rezultat = subprocess.run(
        komanda, text=True, encoding="utf-8", env=os.environ
    )
    trajanje = time.time() - pocetak
    print("==", skripta, "izlazni kod", rezultat.returncode,
          "trajanje", round(trajanje, 2), "s")
    rezultati.append((skripta, rezultat.returncode))

print()
print("=" * 60)
print("GIT")
print("=" * 60)
print(subprocess.check_output(
    ["git", "status", "-sb"], text=True, encoding="utf-8"))
print("lokalno naspram GitHuba:")
print(subprocess.check_output(
    ["git", "rev-list", "--left-right", "--count",
     "HEAD...origin/main"], text=True, encoding="utf-8"))
print("zadnji commit:")
print(subprocess.check_output(
    ["git", "log", "-1", "--oneline"], text=True, encoding="utf-8"))

print("=" * 60)
print("ZAKLJUCAK PROVJERE SVE")
print("=" * 60)
proslo = [s for s, kod in rezultati if kod == 0]
palo = [s for s, kod in rezultati if kod != 0]
for skripta, kod in rezultati:
    stanje = "OK" if kod == 0 else "PALO"
    print(stanje, skripta, "izlazni kod", kod)
print("proslo", len(proslo), "od", len(rezultati))
print("palo", len(palo), palo)
print("ukupno trajanje", round(time.time() - pocetak_sve, 2), "s")
print("svih 156 ostaje, nijedno jednako prekriveno ni prekrizeno")
print("qp = 1")