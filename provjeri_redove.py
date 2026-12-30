# PROVJERI REDOVE qp = 1
# Sta je svaki red u perbit_error fajlovima.
# Lokalno, bez JOB, bez RU. Nista ne mijenja, samo cita.
import json

qp = 1
print("qp =", qp)

for fajl in (
    "adi_v85_20261228_131313.json",
    "full_root_156_v84_zakopcana_20261228_133815.json",
    "full_root_clones_v40_20261227_172056.json",
):
    print()
    print("==", fajl)
    d = json.load(open(fajl, encoding="utf-8"))
    print("kljucevi vrha:", list(d.keys()))
    for k, v in d.items():
        if isinstance(v, (int, float, str, bool)):
            print(" ", k, "=", v)
    rows = d.get("rows", [])
    print("redova:", len(rows))
    for i, red in enumerate(rows):
        print(f" red {i} kljucevi:", list(red.keys()))
        for k, v in red.items():
            if isinstance(v, (int, float, str, bool)):
                print(f"   {k} = {v}")
            elif isinstance(v, list):
                print(f"   {k}: lista {len(v)}, prvi {v[:3]}, zbir {sum(x for x in v if isinstance(x, (int, float))):.4f}")

print()
print("qp = 1")