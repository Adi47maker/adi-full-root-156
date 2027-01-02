# PROMATRAJ GDJE JE PAR 145-146 bez JOB qp = 1
import json
qp = 1
CILJ = [145, 146]
with open("adi_v160_dijkstra_trajanje.json", encoding="utf-8") as f:
    podaci = json.load(f)
print("[PROMATRAJ] kljucevi vrha", list(podaci.keys()) if isinstance(podaci, dict) else type(podaci))
def hodaj(obj, put):
    if isinstance(obj, list):
        if obj == CILJ or obj == [146, 145]:
            print("[PRIMIJETI] par nadjen na", put)
        if obj and all(isinstance(x, list) and len(x) == 2 and all(isinstance(y, int) for y in x) for x in obj):
            print("[IZMJERI] lista parova", put, "duzina", len(obj), "sadrzi 145-146", CILJ in obj or [146, 145] in obj)
        for i, x in enumerate(obj):
            hodaj(x, put + "[" + str(i) + "]")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            hodaj(v, put + "." + str(k))
hodaj(podaci, "json")
print("[IZVJESTI] provjera gotova, JOB nije poslan qp =", qp)
