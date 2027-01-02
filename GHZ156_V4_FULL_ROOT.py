import math, heapq
from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService

N = 156
BACKEND_NAME = "ibm_kingston"

service = QiskitRuntimeService()
backend = service.backend(BACKEND_NAME)
props = backend.properties()
print("Backend:", backend.name, "qubits:", backend.num_qubits)

try:
    edges = backend.coupling_map.get_edges()
except Exception:
    edges = backend.configuration().coupling_map

def cz_error(a, b):
    for name in ("cz", "ecr", "cx"):
        try:
            return props.gate_error(name, [a, b])
        except Exception:
            pass
    return None

neighbors = {i: [] for i in range(N)}
errors = []
seen = set()
for a, b in edges:
    if a < N and b < N and (b, a) not in seen:
        seen.add((a, b))
        err = cz_error(a, b)
        if err is None:
            err = 0.01
        errors.append(err)
        cost = -math.log(max(1e-9, 1 - err))
        neighbors[a].append((cost, b, err))
        neighbors[b].append((cost, a, err))

print("CZ edges measured:", len(errors))
print("CZ error min:", min(errors))
print("CZ error avg:", sum(errors) / len(errors))
print("CZ error max:", max(errors))

def dijkstra_tree(center):
    dist = {center: 0.0}
    parent = {center: None}
    order = []
    heap = [(0.0, center)]
    visited = set()
    while heap:
        d, node = heapq.heappop(heap)
        if node in visited:
            continue
        visited.add(node)
        if parent[node] is not None:
            order.append((parent[node], node))
        for cost, nb, err in neighbors[node]:
            nd = d + cost
            if nb not in dist or nd < dist[nb]:
                dist[nb] = nd
                parent[nb] = node
                heapq.heappush(heap, (nd, nb))
    return parent, order, dist

for center in (78, 117):
    parent, order, dist = dijkstra_tree(center)
    qc = QuantumCircuit(N, N)
    qc.h(center)
    for a, b in order:
        qc.cx(a, b)
    qc.measure(range(N), range(N))
    isa = transpile(qc, backend=backend, optimization_level=3)
    print()
    print("Center q" + str(center))
    print("Qubits reached:", len(parent), "of", N)
    print("Tree edges:", len(order))
    print("Worst path cost:", round(max(dist.values()), 4))
    print("Avg path cost:", round(sum(dist.values()) / len(dist), 4))
    print("ISA depth:", isa.depth())
    print("ISA gates:", isa.count_ops())

print()
print("DRY RUN ONLY - nothing sent to chip, no quota used")
print("FULL ROOT 156 - qp = 1 - 110100010 = 418")