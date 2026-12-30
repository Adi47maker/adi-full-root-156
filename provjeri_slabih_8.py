# PROVJERI SLABIH 8 qp = 1
# Veza slabog kubita sa stablom: dubina, roditelj, grana.
# Lokalno, bez JOB, bez RU. Samo cita.
import json

qp = 1
print("qp =", qp)

slabi = [112, 146, 113, 121, 130, 131, 85, 122]
zdravi = [50, 30, 140, 77, 78]
svi = slabi + zdravi

d = json.load(open("adi_v85_20261228_131313.json", encoding="utf-8"))
print("kljucevi vrha:", list(d.keys()))

def hodaj(objekat, put, dubina=0):
    if dubina > 4:
        return
    if isinstance(objekat, dict):
        print("  " * dubina, put, "dict kljucevi:", list(objekat.keys())[:12])
        for k, v in objekat.items():
            if isinstance(v, (dict, list)):
                hodaj(v, f"{put}.{k}", dubina + 1)
    elif isinstance(objekat, list):
        print("  " * dubina, put, "lista", len(objekat),
              "prvi:", str(objekat[:2])[:160])

hodaj(d, "")

print()
print("CVOROVI slabih i zdravih, gdje god se nadju")
def trazi(objekat, put):
    if isinstance(objekat, dict):
        # cvor kubita: ima qubit ili id ili node
        for kljuc in ("qubit", "id", "node", "index"):
            if objekat.get(kljuc) in svi:
                print(put, objekat)
                break
        for k, v in objekat.items():
            trazi(v, f"{put}.{k}")
    elif isinstance(objekat, list):
        for i, x in enumerate(objekat):
            trazi(x, f"{put}[{i}]")

trazi(d, "")
print("qp = 1")