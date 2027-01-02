import collections
import hashlib
import pathlib

for uzorak in ("*.txt", "*.md", "*.png", "*.jpg", "*.mp4"):
    fajlovi = sorted(pathlib.Path(".").glob(uzorak))
    ukupno = sum(p.stat().st_size for p in fajlovi)
    prazni = [p.name for p in fajlovi if p.stat().st_size == 0]
    hashovi = collections.defaultdict(list)
    for p in fajlovi:
        if p.stat().st_size == 0:
            continue
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        hashovi[h].append(p.name)
    duplikati = [g for g in hashovi.values() if len(g) > 1]
    print(uzorak, "fajlova:", len(fajlovi), "bajta:", ukupno)
    print("  praznih:", len(prazni), prazni)
    print("  duplikat grupa:", len(duplikati))
    for g in duplikati:
        print("  DUPLIKAT", g)

print("qp = 1")