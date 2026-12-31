# kolo_xy4_78.py qp=1
# XX zastita u idle intervalima, nativne kapije rz sx cz x
# y kapija nije nativna, zato XX umjesto XY4
# twirling plan seed 418, lokalno, bez IBM posla, bez RU
import json
import random
from collections import Counter

SEED = 418
CIP = "ibm_kingston"

def napravi_kolo():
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
    qc.measure(range(156), range(156))
    return s, qc, grane

def main():
    print("KOLO XX ZASTITA 78 qp=1 seed", SEED)
    s, qc, grane = napravi_kolo()
    print("stablo korjen", s["korjen"], "grana", s["grana_broj"],
          "dubina stabla", s["najveca_dubina"], "sha256", s["sha256"])
    from qiskit_ibm_runtime import QiskitRuntimeService
    from qiskit.transpiler.preset_passmanagers import (
        generate_preset_pass_manager)
    backend = QiskitRuntimeService().backend(CIP)
    print("cip", CIP, "kubita", backend.num_qubits)
    pm = generate_preset_pass_manager(
        optimization_level=3, backend=backend, seed_transpiler=SEED)
    tqc = pm.run(qc)
    kapije = Counter(tqc.count_ops())
    print("TRANSPILE dubina", tqc.depth(), "kapije", dict(kapije))
    print("cz", kapije.get("cz", 0), "swap", kapije.get("swap", 0))
    # XX zastita u idle intervalima, samo nativna x kapija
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
        print("XX dubina", dd_qc.depth(), "kapije", dict(dd_kapije))
        print("XX dodato x", dd_kapije.get("x", 0) - kapije.get("x", 0),
              "cz", dd_kapije.get("cz", 0),
              "swap", dd_kapije.get("swap", 0))
        print("cijena lijeka dubina", dd_qc.depth() - tqc.depth())
    except Exception as e:
        print("XX NIJE PROSAO lokalno:", type(e).__name__, str(e)[:300])
        print("istina se kaze, zastita se pravi drugim putem")
    rng = random.Random(SEED)
    oznake = Counter()
    for a, b in grane:
        oznaka = rng.choice(["I", "X", "Y", "Z"]) + rng.choice(
            ["I", "X", "Y", "Z"])
        oznake[oznaka] += 1
    print("TWIRLING plan seed", SEED, "grana", len(grane),
          "oznake", dict(sorted(oznake.items())))
    print("twirling se pali na Sampler opcijama kad RU dodju,")
    print("plan je ovdje, posao nije poslan")
    print("korjen noge, deblo trup, grane ruke, plodovi mjerenja")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()