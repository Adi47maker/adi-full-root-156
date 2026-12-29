# PROMATRAJ KALIBRACIJU bez JOB qp = 1
qp = 1
from qiskit_ibm_runtime import QiskitRuntimeService
backend = QiskitRuntimeService().backend("ibm_kingston")
print("[PROMATRAJ] cip", backend.name, "kubita", backend.num_qubits, "korak", backend.target.dt, "qp =", qp)
try:
    print("[PROMATRAJ] status", backend.status())
except Exception as e:
    print("[PROMATRAJ] status nedostupan", e)
citanje = []
for i in range(backend.num_qubits):
    try:
        e = backend.target["measure"][(i,)].error
        if e is not None:
            citanje.append((e, i))
    except Exception:
        pass
print("[IZMJERI] smetnja_citanja zbir", round(sum(e for e, i in citanje), 4), "kubita", len(citanje))
print("[PRIMIJETI] najgore citanje", sorted(citanje, reverse=True)[:5])
veze = []
for par, svojstvo in backend.target["cz"].items():
    if svojstvo is not None and svojstvo.error is not None:
        veze.append((svojstvo.error, par))
print("[IZMJERI] cz veza ukupno", len(veze), "greska zbir", round(sum(e for e, p in veze), 4), "prosjek", round(sum(e for e, p in veze) / len(veze), 6))
print("[PRIMIJETI] najgore cz veze", sorted(veze, reverse=True)[:5])
try:
    svojstva = backend.properties()
    print("[PROMATRAJ] zadnja kalibracija", svojstva.last_update_date)
except Exception as e:
    print("[PROMATRAJ] kalibracija datum nedostupan", e)
print("[IZVJESTI] provjera gotova, JOB nije poslan qp =", qp)
