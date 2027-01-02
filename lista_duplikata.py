import hashlib, subprocess
from collections import defaultdict

fajlovi = subprocess.check_output(
    ["git", "ls-files"], text=True, encoding="utf-8"
).splitlines()

grupe = defaultdict(list)
for f in fajlovi:
    try:
        h = hashlib.sha256(open(f, "rb").read()).hexdigest()
    except OSError:
        continue
    grupe[h].append(f)

def kazna(f):
    n = f.lower()
    k = 0
    if "backup" in n:
        k += 10
    if "copy" in n or "kopija" in n:
        k += 10
    if len(f) <= 6:
        k += 5
    k += len(f) / 100
    return k

dupli = {h: sorted(v, key=kazna) for h, v in grupe.items() if len(v) > 1}
visak = sum(len(v) - 1 for v in dupli.values())

with open("DUPLIKATI_LISTA.md", "w", encoding="utf-8", newline="\n") as out:
    out.write("# Duplikati po SHA-256, qp = 1\n\n")
    out.write(f"Grupa: {len(dupli)}, fajlova viska: {visak}\n\n")
    for i, (h, v) in enumerate(sorted(dupli.items()), 1):
        out.write(f"## Grupa {i}\n\n")
        out.write(f"SHA-256: `{h}`\n\n")
        out.write(f"- OSTAJE: `{v[0]}`\n")
        for f in v[1:]:
            out.write(f"- IDE: `{f}`\n")
        out.write("\n")

print("fajlova ukupno:", len(fajlovi))
print("grupa duplikata:", len(dupli))
print("fajlova viska:", visak)
print("qp = 1")