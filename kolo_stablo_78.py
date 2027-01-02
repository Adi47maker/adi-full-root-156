# kolo_stablo_78.py qp=1
# kolo iz gotovog stabla stablo_78.json, korjen 78 H
# grane roditelj u dijete po dubini, vaga 0101/1010 78|0|78
# transpile lokalno, bez IBM posla, bez RU
import json
from collections import Counter

SEED = 418
CIP = "ibm_kingston"

def main():
    print("KOLO STABLO 78 qp=1 seed", SEED)
    with open("stablo_78.json", encoding="utf-8") as f:
        s = json.load(f)
    print("stablo korjen", s["korjen"], "kazna", s["kazna"],
          "uvezano", s["uvezano"], "grana", s["grana_broj"],
          "dubina", s["najveca_dubina"],
          "zdrave", s["zdrave"], "polu", s["polubolesne"],
          "bolesne", s["bolesne"])
    print("sha256", s["sha256"])
    roditelj = {int(k): v for k, v in s["roditelj"].items()}
    dubina = {int(k): v for k, v in s["dubina"].items()}
    grane = sorted(s["grane"], key=lambda g: dubina[g[1]])
    from qiskit import QuantumCircuit
    qc = QuantumCircuit(156, 156)
    qc.h(s["korjen"])
    for a, b in grane:
        qc.cx(a, b)
    # vaga 0101/1010: neparni kubiti X, 78 nula 78 jedinica
    uzorak = "".join("1" if k % 2 else "0" for k in range(156))
    print("uzorak 0101 duzina", len(uzorak),
          "nula", uzorak.count("0"), "jedinica", uzorak.count("1"))
    for k in range(156):
        if k % 2:
            qc.x(k)
    qc.measure(range(156), range(156))
    print("kolo prije transpile dubina", qc.depth(),
          "kapije", dict(qc.count_ops()))
    from qiskit_ibm_runtime import QiskitRuntimeService
    from qiskit.transpiler.preset_passmanagers import (
        generate_preset_pass_manager)
    backend = QiskitRuntimeService().backend(CIP)
    print("cip", CIP, "kubita", backend.num_qubits)
    pm = generate_preset_pass_manager(
        optimization_level=3, backend=backend, seed_transpiler=SEED)
    tqc = pm.run(qc)
    kapije = Counter(tqc.count_ops())
    print("TRANSPILE dubina", tqc.depth(), "sirina", tqc.num_qubits)
    print("kapije", dict(kapije))
    print("cz", kapije.get("cz", 0), "sx", kapije.get("sx", 0),
          "rz", kapije.get("rz", 0), "x", kapije.get("x", 0),
          "swap", kapije.get("swap", 0),
          "measure", kapije.get("measure", 0))
    print("korjen noge, deblo trup, grane ruke, plodovi mjerenja")
    print("bez IBM posla, bez RU, dokaz prije dokaza")
    print("SUM zbir naspram SUMA sustanje, kvacica se ne brise")
    print("qp = 1")

if __name__ == "__main__":
    main()