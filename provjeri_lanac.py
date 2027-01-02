# PROVJERI LANAC qp = 1
# Manifest veze izvor -> cilj, graditelji, prazan prostor.
# Lokalno, bez JOB, bez RU. Nista ne mijenja, samo cita.
import glob
import hashlib
import json
import os

qp = 1
print("qp =", qp)
print("PROVJERI LANAC")

print()
print("GRADITELJI")
for f in sorted(glob.glob("adi_v*_graditelj.py")):
    print(f, os.path.getsize(f), "B")

print()
print("MANIFEST LANAC")
for f in sorted(glob.glob("adi_v*_manifest.json")):
    try:
        d = json.load(open(f, encoding="utf-8"))
    except Exception as e:
        print(f, "NE CITA SE", e)
        continue
    izvor = d.get("izvor", "?")
    cilj = d.get("cilj", "?")
    print(d.get("verzija", f), d.get("backend", "?"),
          izvor, "->", cilj)
    for ime, kljuc in ((izvor, "sha256_izvor"), (cilj, "sha256_cilj")):
        if ime == "?" or kljuc not in d:
            continue
        if not os.path.exists(ime):
            print("   FALI FAJL", ime)
            continue
        h = hashlib.sha256(open(ime, "rb").read()).hexdigest()
        stanje = "SIGIL OK" if h == d[kljuc] else "SIGIL SE NE SLAZE"
        print("  ", ime, stanje)

print()
print("qp = 1")