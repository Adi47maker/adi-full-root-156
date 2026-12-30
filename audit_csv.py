import collections
import csv
import hashlib
import pathlib

ok = 0
prazni = []
slomljeni = []
hashovi = collections.defaultdict(list)
ukupno_bajta = 0
redova_ukupno = 0

for p in sorted(pathlib.Path(".").glob("*.csv")):
    velicina = p.stat().st_size
    ukupno_bajta += velicina
    if velicina == 0:
        prazni.append(p.name)
        continue
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for dio in iter(lambda: f.read(1024 * 1024), b""):
            h.update(dio)
    hashovi[h.hexdigest()].append((p.name, velicina))
    try:
        with open(p, "r", encoding="utf-8", newline="") as f:
            redovi = list(csv.reader(f))
        redova_ukupno += len(redovi)
        ok += 1
    except Exception as e:
        slomljeni.append((p.name, str(e)[:80]))

duplikat_grupa = 0
duplikat_bajta = 0
for grupa in hashovi.values():
    if len(grupa) > 1:
        duplikat_grupa += 1
        duplikat_bajta += grupa[0][1] * (len(grupa) - 1)

print("qp = 1")
print("csv ukupno bajta:", ukupno_bajta)
print("csv ispravnih:", ok)
print("csv redova ukupno:", redova_ukupno)
print("csv praznih:", len(prazni))
for ime in prazni:
    print("PRAZAN", ime)
print("csv slomljenih:", len(slomljeni))
for ime, opis in slomljeni:
    print("SLOMLJEN", ime, opis)
print("duplikat grupa:", duplikat_grupa)
print("duplikat bajta viska:", duplikat_bajta)