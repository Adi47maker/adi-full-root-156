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
    return 0.01

def readout_error(i):
    try:
        return props.readout_error(i)
    except Exception:
        return 0.01

neighbors = {i: [] for i in range(N)}
seen = set()
for a, b in edges:
    if a < N and b < N and (b, a) not in seen:
        seen.add((a, b))
        err = cz_error(a, b)
        cost = -math.log(max(1e-9, 1 - err))
        neighbors[a].append((cost, b, err))
        neighbors[b].append((cost, a, err))

# Centar: kubit s najmanjom greškom očitavanja i jakim vezama
center = min(range(N), key=lambda i: readout_error(i) + sum(c for c, _, _ in neighbors[i]) / max(1, len(neighbors[i])))
print("Best center by measurement: q" + str(center))
print("Center readout error:", readout_error(center))

# Najjače stablo: Prim, najmanja ukupna greška veza
parent = {center: None}
order = []
heap = [(c, center, nb, err) for c, nb, err in neighbors[center]]
heapq.heapify(heap)
total_cost = 0.0
while heap and len(parent) < N:
    cost, a, b, err = heapq.heappop(heap)
    if b in parent:
        continue
    parent[b] = a
    order.append((a, b))
    total_cost += cost
    for c, nb, e in neighbors[b]:
        if nb not in parent:
            heapq.heappush(heap, (c, b, nb, e))

print("Qubits reached:", len(parent), "of", N)
print("Tree edges:", len(order))
print("Predicted tree survival:", round(math.exp(-total_cost) * 100, 2), "%")

qc = QuantumCircuit(N, N)
qc.h(center)
for a, b in order:
    qc.cx(a, b)
qc.measure(range(N), range(N))

isa_circuit = transpile(qc, backend=backend, optimization_level=3)
print("ISA depth:", isa_circuit.depth())
print("ISA gates:", isa_circuit.count_ops())
print()
print("DRY RUN ONLY - nothing sent to chip, no quota used")
print("FULL ROOT 156 - qp = 1 - 110100010 = 418")