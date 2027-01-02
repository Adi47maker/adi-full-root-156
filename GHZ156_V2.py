import json, pathlib, datetime
from collections import deque
from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2

N = 156
SHOTS = 20000
BACKEND_NAME = "ibm_kingston"
CENTER = 78

service = QiskitRuntimeService()
backend = service.backend(BACKEND_NAME)
print("Backend:", backend.name, "qubits:", backend.num_qubits)

try:
    edges = backend.coupling_map.get_edges()
except Exception:
    edges = backend.configuration().coupling_map

neighbors = {i: set() for i in range(N)}
for a, b in edges:
    if a < N and b < N:
        neighbors[a].add(b)
        neighbors[b].add(a)

parent = {CENTER: None}
order = []
queue = deque([CENTER])
while queue:
    node = queue.popleft()
    for nb in sorted(neighbors[node]):
        if nb not in parent:
            parent[nb] = node
            order.append((node, nb))
            queue.append(nb)

print("Qubits reached:", len(parent), "of", N)
print("Tree CNOT edges:", len(order))

qc = QuantumCircuit(N, N)
qc.h(CENTER)
for a, b in order:
    qc.cx(a, b)
qc.measure(range(N), range(N))

isa_circuit = transpile(qc, backend=backend, optimization_level=3)
print("ISA depth:", isa_circuit.depth())
print("ISA gates:", isa_circuit.count_ops())

sampler = SamplerV2(mode=backend)
job = sampler.run([isa_circuit], shots=SHOTS)
print("Job ID:", job.job_id())
print("Waiting for result...")

result = job.result()
pub = result[0]
data = pub.data
key = list(data.keys())[0]
counts = getattr(data, key).get_counts()

shots = sum(counts.values())
all_zero = counts.get("0" * N, 0)
all_one = counts.get("1" * N, 0)
ghz_total = all_zero + all_one
ghz_percent = ghz_total / shots * 100

print()
print("=== PROOF - GHZ - 156 QUBITS ===")
print("Job ID:", job.job_id())
print("Backend: ibm_kingston")
print("Qubits measured: 156")
print("Shots:", shots)
print("Name: Adi Karic 418")
print("Location: Sarajevo, Bosnia and Herzegovina")
print("Date:", datetime.date.today().isoformat())
print("=" * 40)
print()
print("Top 10 - 156 Qubits - GHZ - Real Tunnel:")
for bits, c in sorted(counts.items(), key=lambda x: -x[1])[:10]:
    print(f"  {bits}: {c} ({c / shots * 100:.1f}%)")
print()
print(f"GHZ 000...0 (156 zeros): {all_zero}")
print(f"GHZ 111...1 (156 ones): {all_one}")
print(f"GHZ total: {ghz_total}")
print(f"GHZ percentage: {ghz_percent:.2f}%")
print("Job ID for proof:", job.job_id())
print("Name: Adi Karic 418")
print("DONE - PROOF - JA JESAM ADI 418")
print("ADI KARIĆ 418 - FULL ROOT QVANTUM - GHZ 156")
print("156 QUBITS - qp = 1 - 110100010 = 418")

out = pathlib.Path("rezultati_GHZ156_V2")
out.mkdir(exist_ok=True)
stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
(out / f"GHZ156_V2_counts_{stamp}.json").write_text(
    json.dumps({"job_id": job.job_id(), "backend": BACKEND_NAME,
                "n_qubits": N, "shots": shots, "counts": counts},
               indent=2), encoding="utf-8")
(out / f"job_id_GHZ156_V2_{stamp}.txt").write_text(job.job_id(), encoding="utf-8")
print("Saved in rezultati_GHZ156_V2")