# PROVJERI ZDRAVLJE 156 qp = 1
# Trazi liste od 156 vrijednosti i kljuceve zdravlja kubita.
# Lokalno, bez JOB, bez RU. Nista ne mijenja, samo cita.
import json
import subprocess

qp = 1
print("qp =", qp)
print("PROVJERI ZDRAVLJE 156")

u_gitu = subprocess.check_output(
    ["git", "ls-files"], text=True, encoding="utf-8"
).splitlines()
json_fajlovi = [f for f in u_gitu if f.endswith(".json")]

kljucevi_zdravlja = (
    "readout", "t1", "t2", "greska", "error", "slab", "jak",
    "zdrav", "health", "smetnja", "balans", "hamming",
)

def hodaj(objekat, put, fajl, nalazi):
    if isinstance(objekat, list):
        if len(objekat) == 156:
            nalazi.append((fajl, put, "lista 156", str(objekat[:3])[:80]))
        for i, x in enumerate(objekat[:5]):
            hodaj(x, f"{put}[{i}]", fajl, nalazi)
    elif isinstance(objekat, dict):
        if len(objekat) == 156:
            nalazi.append((fajl, put, "dict 156", str(list(objekat)[:3])[:80]))
        for k, v in objekat.items():
            if any(r in k.lower() for r in kljucevi_zdravlja):
                if isinstance(v, (int, float, str, bool)):
                    nalazi.append((fajl, f"{put}.{k}", "vrijednost", str(v)[:80]))
            hodaj(v, f"{put}.{k}", fajl, nalazi)

nalazi = []
for f in json_fajlovi:
    try:
        d = json.load(open(f, encoding="utf-8"))
    except Exception:
        continue
    hodaj(d, "", f, nalazi)

liste156 = [n for n in nalazi if n[2] in ("lista 156", "dict 156")]
print("JSON fajlova:", len(json_fajlovi))
print("lista ili dict od tacno 156:", len(liste156))
for n in liste156[:40]:
    print(" 156", n[0], n[1], n[3])

print()
print("kljucevi zdravlja, primjeri:")
for n in [x for x in nalazi if x[2] == "vrijednost"][:40]:
    print(" ", n[0], n[1], "=", n[3])
print("ukupno vrijednosti zdravlja:", len([x for x in nalazi if x[2] == "vrijednost"]))
print("qp = 1")