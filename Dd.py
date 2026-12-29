# PROMATRAJ MRTVE VEZE U STABLU bez JOB qp = 1
import json, os
qp = 1
MRTVE = {(147, 146), (146, 145), (131, 130)}
def norm(a, b):
    return (min(a, b), max(a, b))
mrtve = {norm(a, b) for a, b in MRTVE}
grane = []
def trazi(obj):
    if isinstance(obj, list):
        if len(obj) == 2 and all(isinstance(x, int) for x in obj):
            grane.append(norm(obj[0], obj[1]))
        else:
            for x in obj:
                trazi(x)
    elif isinstance(obj, dict):
        for x in obj.values():
            trazi(x)
with open("adi_v160_dijkstra_trajanje.json", encoding="utf-8") as f:
    trazi(json.load(f))
jedinstvene = sorted(set(grane))
print("[PROMATRAJ] parova u json", len(grane), "jedinstvenih", len(jedinstvene), "qp =", qp)
for par in sorted(mrtve):
    print("[PRIMIJETI] mrtva veza", par, "u stablu", par in jedinstvene)
def komponente(veze):
    susjedi = {i: set() for i in range(156)}
    for a, b in veze:
        if 0 <= a < 156 and 0 <= b < 156:
            susjedi[a].add(b); susjedi[b].add(a)
    vidjeni = set(); dijelovi = []
    for i in range(156):
        if i in vidjeni:
            continue
        red = [i]; dio = []
        while red:
            x = red.pop()
            if x in vidjeni:
                continue
            vidjeni.add(x); dio.append(x); red.extend(susjedi[x])
        dijelovi.append(sorted(dio))
    return sorted(dijelovi, key=len, reverse=True)
for ime, veze in [("sve grane", jedinstvene), ("bez mrtvih", [g for g in jedinstvene if g not in mrtve])]:
    dijelovi = komponente(veze)
    print("[IZMJERI]", ime, "grana", len(veze), "komponenti", len(dijelovi), "velicine", [len(d) for d in dijelovi[:10]])
print("[IZVJESTI] provjera gotova, JOB nije poslan qp =", qp)
