# PROVJERI CENTRE qp = 1
# Slabi 8 naspram centers_B, centers_C, no_h.
# Lokalno, bez JOB, bez RU. Samo cita.
import json
import subprocess

qp = 1
print("qp =", qp)

slabi = [112, 146, 113, 121, 130, 131, 85, 122]
f_slabi = [0, 2, 7]
zdravi = [50, 30, 140, 118, 20, 77, 78]

for fajl in (
    "adi_v85_20261228_131313.json",
    "full_root_156_v84_zakopcana_20261228_133815.json",
):
    d = json.load(open(fajl, encoding="utf-8"))
    cb = d.get("centers_B", [])
    cc = d.get("centers_C", [])
    nh = d.get("no_h", [])
    print()
    print("==", fajl)
    print("centers_B", len(cb), cb)
    print("centers_C", len(cc), cc)
    print("no_h", len(nh), nh)
    print("slabi 8 u centers_B:", [q for q in slabi if q in cb])
    print("slabi 8 u centers_C:", [q for q in slabi if q in cc])
    print("slabi 8 u no_h:", [q for q in slabi if q in nh])
    print("F slabi 0 2 7 u no_h:", [q for q in f_slabi if q in nh])
    print("F slabi 0 2 7 u centers_B:", [q for q in f_slabi if q in cb])
    print("zdravi u centers_B:", [q for q in zdravi if q in cb])
    print("zdravi u centers_C:", [q for q in zdravi if q in cc])
    print("zdravi u no_h:", [q for q in zdravi if q in nh])
    print("B i C zajednicki centri:", sorted(set(cb) & set(cc)))
    print("samo B:", sorted(set(cb) - set(cc)))
    print("samo C:", sorted(set(cc) - set(cb)))

print()
print("KOD: gdje se centers_B i no_h grade")
u_gitu = subprocess.check_output(
    ["git", "ls-files"], text=True, encoding="utf-8"
).splitlines()
for f in u_gitu:
    if not f.endswith(".py"):
        continue
    try:
        linije = open(f, encoding="utf-8", errors="ignore").read().splitlines()
    except Exception:
        continue
    for i, linija in enumerate(linije, 1):
        if "centers_B" in linija or "no_h" in linija:
            if "=" in linija and "==" not in linija:
                print(f"{f}:{i}: {linija.strip()[:140]}")
                break

print("qp = 1")