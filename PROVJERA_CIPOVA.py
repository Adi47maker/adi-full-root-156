from collections import deque
from qiskit_ibm_runtime import QiskitRuntimeService

N = 156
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
            neighbors[a].append(b)
            neighbors[b].append(a)

    layer = {78: 0}
    queue = deque([78])
    while queue:
        node = queue.popleft()
        for nb in neighbors[node]:
            if nb not in layer:
                layer[nb] = layer[node] + 1
                queue.append(nb)

    print()
    print(name, "qubits:", backend.num_qubits)
    print("Broken edges:", broken)
    print("Qubits reached from q78:", len(layer), "of", N)
    print("Unreached:", sorted(set(range(N)) - set(layer)))
    print("Max layer:", max(layer.values()) if layer else None)

print()
print("LOCAL ONLY - nothing sent to chip, no quota used")