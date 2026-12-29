# PROMATRAJ RUTU OKO 145-146 bez JOB qp = 1
qp = 1
from qiskit_ibm_runtime import QiskitRuntimeService
backend = QiskitRuntimeService().backend("ibm_kingston")
veze = {}
for (a, b), svojstvo in backend.target["cz"].items():
    if svojstvo is not None and svojstvo.error is not None:
        veze[(a, b)] = svojstvo.error
def susjedi(x):
    rez = []
    for (a, b), e in veze.items():
        if a == x:
            rez.append((e, b))
        elif b == x:
            rez.append((e, a))
    return sorted(rez)
for x in (145, 146):
    print("[PROMATRAJ] susjedi", x, susjedi(x))
putevi = []
for e1, x in susjedi(145):
    if x == 146:
        continue
    for e2, y in susjedi(x):
        if y == 146:
            putevi.append((e1 + e2, [145, x, 146], [e1, e2]))
        if y in (145, 146):
            continue
        for e3, z in susjedi(y):
            if z == 146:
                putevi.append((e1 + e2 + e3, [145, x, y, 146], [e1, e2, e3]))
for zbir, put, greske in sorted(putevi)[:10]:
    print("[PRIMIJETI] ruta", put, "greske", [round(e, 6) for e in greske], "zbir", round(zbir, 6))
print("[IZVJESTI] ruta gotova, JOB nije poslan qp =", qp)
