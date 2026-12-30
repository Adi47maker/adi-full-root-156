# PROVJERI TERET qp = 1
# per_center_error po imenu centra + trazi coupling, readout,
# members, owner, depth u bazama. Lokalno, bez JOB, bez RU.
import json
import subprocess

qp = 1
print("qp =", qp)

slabi = [112, 146, 113, 121, 130, 131, 85, 122]
zdravi = [50, 30, 140, 20, 150, 108, 77, 78]

d = json.load(open("adi_v85_20261228_131313.json", encoding="utf-8"))
for red in d["rows"]:
    if red["name"] == "F":
        continue
    centri = d["centers_B"] if red["name"] == "B" else d["centers_C"]
    pce = red["per_center_error"]
    parovi = sorted(zip(centri, pce), key=lambda x: x[1])
    rjecnik = dict(parovi)
    print()
    print(red["name"], "centara", len(centri), "per_center", len(pce))
    print(" najmanja greska centra:",
          [(c, round(v, 5)) for c, v in parovi[:8]])
    print(" najveca greska centra:",
          [(c, round(v, 5)) for c, v in parovi[-8:]][::-1])
    print(" slabi centri:",
          [(c, round(rjecnik[c], 5)) for c in slabi if c in rjecnik])
    print(" zdravi centri:",
          [(c, round(rjecnik[c], 5)) for c in zdravi if c in rjecnik])
    print(" zbir per_center:", round(sum(pce), 5),
          "hamming reda:", red["hamming"])

print()
print("TRAZIM coupling, readout, members, owner, depth, neighbors, edges")
u_gitu = subprocess.check_output(
    ["git", "ls-files"], text=True, encoding="utf-8"
).splitlines()
kljucevi = ("coupling", "readout", "members", "owner",
            "depth", "neighbors", "edges")
brojac = {k: 0 for k in kljucevi}
primjeri = {k: [] for k in kljucevi}

def hodaj(objekat, fajl, put):
    if isinstance(objekat, dict):
        for k, v in objekat.items():
            for rijec in kljucevi:
                if rijec in k.lower():
                    brojac[rijec] += 1
                    if len(primjeri[rijec]) < 5:
                        primjeri[rijec].append(f"{fajl} {put}.{k}")
            hodaj(v, fajl, f"{put}.{k}")
    elif isinstance(objekat, list):
        for x in objekat[:3]:
            hodaj(x, fajl, put)

for f in u_gitu:
    if f.endswith(".json"):
        try:
            hodaj(json.load(open(f, encoding="utf-8")), f, "")
        except Exception:
            pass

for k in kljucevi:
    print(k, brojac[k], primjeri[k])

print("qp = 1")