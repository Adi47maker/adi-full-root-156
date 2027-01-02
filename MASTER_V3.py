# MASTER V3 - veza svih skripti - princip NAOPAKO V3
# Zapečaćene se ne uvoze, ne pokreću, ne kompajliraju. Samo mjerenje.
import glob
import hashlib
import os
import py_compile
import subprocess
import sys
import tempfile

FOLDER = os.path.dirname(os.path.abspath(__file__))
OCEKIVANO_ZAPECACENIH = 7
ORIGINAL = "V431_FINAL2.py"
ORIGINAL_HASH_POCETAK = "df0c2b09"

OBAVEZNE = [
    "ALGORITAM_ADI_qp_FACEBOOK.py",
    "ALGORITAM_ADI_qp_INSTAGRAM.py",
    "ALGORITAM_ADI_qp_THREADS.py",
    "ALGORITAM_ADI_qp_X.py",
    "ALGORITAM_ADI_qp_FINAL.py",
    "ALGORITAM_ADI_qp_SUOCI.py",
    "NAOPAKO_V3.py",
]

def provjeri_datoteku(ime):
    put = os.path.join(FOLDER, ime)
    postoji = os.path.exists(put)
    velicina = os.path.getsize(put) if postoji else 0
    ime_tacno = "-" not in ime and ime.endswith(".py")
    sintaksa = 0
    if postoji and velicina > 0:
        try:
            with tempfile.TemporaryDirectory() as tmp:
                py_compile.compile(put, cfile=os.path.join(tmp, "provjera.pyc"), doraise=True)
            sintaksa = 1
        except Exception as e:
            print(ime, "SINTAKSA GRESKA:", e)
    ok = 1 if postoji and velicina > 0 and ime_tacno and sintaksa == 1 else 0
    print(ime, velicina, "bytes, sintaksa =", sintaksa, ", tacno =", ok)
    return ok

def hash_datoteke(put):
    h = hashlib.sha256()
    with open(put, "rb") as f:
        for dio in iter(lambda: f.read(65536), b""):
            h.update(dio)
    return h.hexdigest()

def pokreni(ime, trazi):
    put = os.path.join(FOLDER, ime)
    if not os.path.exists(put):
        print(ime, "FALI, tacno = 0")
        return 0
    rezultat = subprocess.run([sys.executable, put], capture_output=True, text=True, encoding="utf-8", errors="replace")
    ok = 1 if trazi in rezultat.stdout and rezultat.returncode == 0 else 0
    print(ime, "pokrenuta, returncode =", rezultat.returncode, ", trazi:", trazi, ", tacno =", ok)
    if rezultat.returncode != 0 and rezultat.stderr:
        print("GRESKA iz", ime)
        print(rezultat.stderr)
    return ok

print("MASTER V3 - veza svih skripti")
print("Folder:", FOLDER)
print()

rezultati = [provjeri_datoteku(ime) for ime in OBAVEZNE]

print()
print("Zapečaćene V43x, samo mjerenje, ne diraju se:")
zapecacene = sorted(glob.glob(os.path.join(FOLDER, "V43*.py")))
broj_ok = 1 if len(zapecacene) == OCEKIVANO_ZAPECACENIH else 0
print("Nadjeno zapečaćenih:", len(zapecacene), ", ocekivano:", OCEKIVANO_ZAPECACENIH, ", tacno =", broj_ok)
rezultati.append(broj_ok)

for put in zapecacene:
    ime = os.path.basename(put)
    velicina = os.path.getsize(put)
    puni_hash = hash_datoteke(put)
    crtica = " CRTICA U IMENU" if "-" in ime else ""
    ok = 1 if velicina > 0 else 0
    print(ime, velicina, "bytes, sha256:", puni_hash, crtica, ", tacno =", ok)
    rezultati.append(ok)
    if ime == ORIGINAL:
        hash_ok = 1 if puni_hash.startswith(ORIGINAL_HASH_POCETAK) else 0
        print(ORIGINAL, "hash otisak", ORIGINAL_HASH_POCETAK, ", tacno =", hash_ok)
        rezultati.append(hash_ok)

if ORIGINAL not in [os.path.basename(p) for p in zapecacene]:
    print(ORIGINAL, "FALI, hash otisak, tacno = 0")
    rezultati.append(0)

print()
rezultati.append(pokreni("NAOPAKO_V3.py", "SVE = 1"))
rezultati.append(pokreni("ALGORITAM_ADI_qp_SUOCI.py", "provjera jakog teksta: True"))

print()
print("SVE =", 1 if all(r == 1 for r in rezultati) else 0)
print("Ogledalo je Da Vinci. Rotacija je tvoja.")
print("Ø - i qp !")
print("Ceka se 24.12.2026 - 12:37 - ibm_kingston")
