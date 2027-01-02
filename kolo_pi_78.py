# kolo_pi_78.py qp=1
# Pi kolo, X baza, H na svih 156 prije mjerenja
# isto stablo korjen 78, ista vaga 0101/1010
# Pi A bez zastite, Pi B XX zastita, lokalno, bez RU
import json
from collections import Counter

SEED = 418
CIP = "ibm_kingston"

def napravi_pi_kolo():
    with open("stablo_78.json", encoding="utf-8") as f:
        s = json.load(f)
    dubina = {int(k): v for k, v in s["dubina"].items()}
    grane = sorted(s["grane"], key=lambda g: dubina[g[1]])
    from qiskit import QuantumCircuit
    qc = QuantumCircuit(156, 156)
    qc.h(s["korjen"])
    for a, b in grane:
        qc.cx(a, b)
    for k in range(156):
        if k % 2:
            qc.x(k)
    # X baza: H na svih prije mjerenja, paritet faza Pi
    for k in range(156):
        qc.h(k)
    qc.measure(range(156), range(156))
    return s, qc

def transpile_i_xx(qc, backend):
    from qiskit.transpiler.preset_passmanagers import (
        generate_preset_pass_manager)
    pm = generate_preset_pass_manager(
        optimization_level=3, backend=backend, seed_transpiler=SEED)
    tqc = pm.run(qc)
    kapije = Counter(tqc.count_ops())
    print("PI A bez zastite dubina", tqc.depth(),
          "kapije", dict(kapije))
    print("PI A cz", kapije.get("cz", 0),
          "sx", kapije.get("sx", 0), "rz", kapije.get("rz", 0),
          "x", kapije.get("x", 0), "swap", kapije.get("swap", 0),
          "measure", kapije.get("measure", 0))
    try:
        from qiskit.transpiler import PassManager
        from qiskit.transpiler.passes import (
            ALAPScheduleAnalysis, PadDynamicalDecoupling)
        from qiskit.circuit.library import XGate
        durations = backend.target.durations()
        dd_pm = PassManager([
            ALAPScheduleAnalysis(durations),
            PadDynamicalDecoupling(durations, [XGate(), XGate()]),
        ])
        dd_qc = dd_pm.run(tqc)
        dd_kapije = Counter(dd_qc.count_ops())
        print("PI B XX zastita dubina", dd_qc.depth(),
              "kapije", dict(dd_kapije))
        print("PI B dodato x", dd_kapije.get("x", 0) - kapije.get("x", 0),
              "cz", dd_kapije.get("cz", 0),
              "swap", dd_kapije.get("swap", 0))
        print("cijena lijeka dubina", dd_qc.depth() - tqc.depth())
    except Exception as e:
        print("PI B XX NIJE PROSAO:", type(e).__name__, str(e)[:300])

def main():
    print("KOLO PI 78 qp=1 seed", SEED)
    s, qc = napravi_pi_kolo()
    print("stablo korjen", s["korjen"], "grana", s["grana_broj"],
          "dubina stabla", s["najveca_dubina"], "sha256", s["sha256"])
    print("vaga 0101/1010 78 nula 78 jedinica, H na svih 156, X baza")
    print("kolo prije transpile dubina", qc.depth(),
          "kapije", dict(qc.count_ops()))
    from qiskit_ibm_runtime import QiskitRuntimeService
    backend = QiskitRuntimeService().backend(CIP)
    print("cip", CIP, "kubita", backend.num_qubits)
    transpile_i_xx(qc, backend)
    print("P kolo bilo: A dubina 56, B XX dubina 65, cz 155, swap 0")
    print("Pi paritet faza: parno minus neparno kroz ukupno")
    print("F (P + Pi) / 2, iznad 0.5 DOKAZANO")
    print("bez IBM posla, bez RU, dokaz prije dokaza")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()