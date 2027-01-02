import math
from collections import deque
from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService

N = 156
CENTER = 78
service = QiskitRuntimeService()

for name in ("ibm_kingston", "ibm_fez"):
    backend = service.backend(name)
    props = backend.properties()
    try:
        edges = backend.coupling_map.get_edges()
    except Exception:
        edges = backend.configuration().coupling_map

    def cz_error(a, b):
        for gate in ("cz", "ecr", "cx"):
            try:
                return props.gate_error(gate, [a, b])
            except Exception:
                pass
        return 0.01

    neighbors = {i: [] for i in range(N)}
    broken = []
    seen = set()
    for a, b in edges:
        if a < N and b < N and (b, a) not in seen:
            seen.add((a, b))
            err = cz_error(a, b)
            if err >= 0.5:
                broken.append((a, b))
                continue
            neighbors[a].append((b, err))
            neighbors[b].append((a, err))

    layer = {CENTER: 0}
    queue = deque([CENTER])
    while queue:
        node = queue.popleft()
        for nb, err in neighbors[node]:
            if nb not in layer:
                layer[nb] = layer[node] + 1
                queue.append(nb)

    unreached = sorted(set(range(N)) - set(layer))
    order = []
    used = []
    for node in sorted(layer, key=lambda x: layer[x]):
        if node == CENTER:
            continue
        candidates = [(err, nb) for nb, err in neighbors[node]
                      if layer.get(nb, 999) == layer[node] - 1]
        err, par = min(candidates)
        order.append((par, node))
        used.append((err, par, node))

    errors = [e for e, _, _ in used]
    worst = max(used)
    survival = 1.0
    for e in errors:
        survival *= (1 - e)

    qc = QuantumCircuit(N, N)
    qc.h(CENTER)
    for a, b in order:
        qc.cx(a, b)
    qc.measure(range(N), range(N))
    isa = transpile(qc, backend=backend, optimization_level=3)

    print()
    print(name)
    print("Broken edges:", broken)
    print("Connected qubits:", len(layer), "of", N, "| Unreached:", unreached)
    print("Tree edges:", len(order))
    print("Tree CZ error avg:", sum(errors) / len(errors))
    print("Tree CZ error max:", worst[0], "on edge", worst[1], "->", worst[2])
    print("Predicted tree survival:", round(survival * 100, 4), "%")
    print("ISA depth:", isa.depth())
    print("ISA gates:", isa.count_ops())

print()
print("LOCAL ONLY - nothing sent to chip, no quota used")
print("FULL ROOT 155+1 - qp = 1 - 110100010 = 418")