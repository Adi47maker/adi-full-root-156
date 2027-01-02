from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Simulator provjera kola V20 nadogradnja - bez kvote, bez cipa
# BFS stablo zamijenjeno lancem 0-1-2-...-63, kolo je isto
qp = 1
NODES = 156
PENS = [0.0, 0.005, 0.010, 0.015, 0.020, 0.025, 0.030]
SHOTS = 20000


def build(pen):
    qc = QuantumCircuit(NODES, NODES)
    qc.h(0)
    for i in range(NODES - 1):
        qc.cx(i, i + 1)
    qc.barrier()
    for i in range(NODES):
        if i % 2 == 1:
            qc.x(i)
    for i in range(NODES):
        qc.rx(pen, i)
    qc.barrier()
    qc.measure(range(NODES), range(NODES))
    return qc


def population(counts):
    a = "".join("1" if i % 2 == 1 else "0" for i in range(NODES))[::-1]
    b = "".join("0" if c == "1" else "1" for c in a)
    total = sum(counts.values())
    return 100.0 * (counts.get(a, 0) + counts.get(b, 0)) / total


sim = AerSimulator(method="matrix_product_state")
for pen in PENS:
    counts = sim.run(build(pen), shots=SHOTS, seed_simulator=418).result().get_counts()
    print(f"pen{pen:.3f}: simulator population {population(counts):.4f}%")
print("qp = 1")
