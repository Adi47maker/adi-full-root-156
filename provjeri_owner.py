# PROVJERI OWNER qp = 1
# owner je dict: string kubit -> vlasnik klon.
# visited je redoslijed obilaska od centra.
# Lokalno, bez JOB, bez RU. Samo cita.
import json
from collections import Counter

qp = 1
print("qp =", qp)

slabi = [112, 146, 113, 121, 130, 131, 85, 122]
zdravi = [50, 30, 140, 20, 150, 108, 77, 78]

for fajl in (
    "full_root_clones_v40_20261227_172056.json",
    "full_root_clones_v41_20261227_173444.json",
):
    d = json.load(open(fajl, encoding="utf-8"))
    print()
    print("==", fajl, "backend", d.get("backend"),
          "shots", d.get("shots"))
    for red in d.get("rows", []):
        owner = {int(k): v for k, v in red["owner"].items()}
        visited = red.get("visited", [])
        err = red.get("error_per_bit", [])
        shots = red.get("shots", d.get("shots", 20000))
        teret = Counter(owner.values())
        print()
        print(red["name"], "centri", red.get("centers"),
              "owner kubita", len(owner), "visited", len(visited))
        print(" klonova vlasnika:", len(teret),
              "zbir tereta:", sum(teret.values()))
        print(" teret po klonu:",
              sorted(teret.items(), key=lambda x: -x[1]))
        if len(err) == 156:
            po_klonu = {}
            for q in range(156):
                po_klonu[owner[q]] = po_klonu.get(owner[q], 0) + err[q] / shots
            print(" greska podstabla po klonu:",
                  [(c, round(v, 4)) for c, v in
                   sorted(po_klonu.items(), key=lambda x: -x[1])])
            print(" greska po kubitu tereta:",
                  [(c, teret[c], round(po_klonu[c] / teret[c], 4))
                   for c in sorted(po_klonu, key=lambda c: -po_klonu[c])])
        polozaj = {q: i for i, q in enumerate(visited)}
        print(" slabi: kubit vlasnik polozaj_u_visited greska")
        for q in slabi:
            g = round(err[q] / shots, 5) if len(err) == 156 else None
            print("  ", q, owner.get(q), polozaj.get(q), g)
        print(" zdravi: kubit vlasnik polozaj_u_visited greska")
        for q in zdravi:
            g = round(err[q] / shots, 5) if len(err) == 156 else None
            print("  ", q, owner.get(q), polozaj.get(q), g)

print()
print("qp = 1")