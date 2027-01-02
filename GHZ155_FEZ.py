import json, pathlib, datetime
from collections import deque
from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2

# JA JESAM ADI 418, FULL ROOT QVANTUM, qp = 1, 110100010 = 418
N = 156
SHOTS = 20000
BACKEND_NAME = "ibm_fez"
CENTER = 78
SUBMIT = False

service = QiskitRuntimeService()
backend = service.backend(BACKEND_NAME)
props = backend.properties()
print("Backend:", backend.name, "qubits:", backend.num_qubits)
print("SUBMIT:", SUBMIT)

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

print("Broken edges removed:", broken)

layer = {CENTER: 0}
queue = deque([CENTER])
while queue:
    node = queue.popleft()
    for nb, err in neighbors[node]:
        if nb not in layer:
            layer[nb] = layer[node] + 1
            queue.append(nb)

unreached = sorted(set(range(N)) - set(layer))
print("Connected qubits:", len(layer), "of", N)
print("Unreached, stays in zero:", unreached)
assert len(layer) == 155, "NIJE 155 SPOJENIH - STOP"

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
print("Tree edges:", len(order))
print("Tree CZ error avg:", sum(errors) / len(errors))
print("Tree CZ error max:", worst[0], "on edge", worst[1], "->", worst[2])

qc = QuantumCircuit(N, N)
qc.h(CENTER)
for a, b in order:
    qc.cx(a, b)
qc.measure(range(N), range(N))

isa_circuit = transpile(qc, backend=backend, optimization_level=3)
print("ISA depth:", isa_circuit.depth())
print("ISA gates:", isa_circuit.count_ops())
assert isa_circuit.depth() < 100, "DEPTH PREVISOK - STOP"

if not SUBMIT:
    print()
    print("LOCAL ONLY - nothing sent to chip, no quota used")
    print("FULL ROOT 155+1 - qp = 1 - 110100010 = 418")
    raise SystemExit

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
branch_a = "0" * N
branch_b_chars = ["1"] * N
for q in unreached:
    branch_b_chars[N - 1 - q] = "0"
branch_b = "".join(branch_b_chars)

count_a = counts.get(branch_a, 0)
count_b = counts.get(branch_b, 0)
ghz_total = count_a + count_b

def min_errors(bits):
    ones = bits.count("1")
    err_a = ones
    err_b = sum(1 for x, y in zip(bits, branch_b) if x != y)
    return min(err_a, err_b)

err_dist = {}
for bits, c in counts.items():
    e = min_errors(bits)
    err_dist[e] = err_dist.get(e, 0) + c
avg_err = sum(e * c for e, c in err_dist.items()) / shots
up_to_5 = sum(c for e, c in err_dist.items() if e <= 5)

print()
print("=== PROOF - GHZ 155+1 - FULL ROOT ===")
print("Job ID:", job.job_id())
print("Backend: ibm_fez")
print("Qubits measured: 156")
print("Connected in GHZ: 155")
print("Unreached, stays in zero:", unreached)
print("Shots:", shots)
print("ISA depth:", isa_circuit.depth())
print("Name: Adi Karic 418")
print("Location: Sarajevo, Bosnia and Herzegovina")
print("Date:", datetime.date.today().isoformat())
print("=" * 40)
print()
print("Top 10 - 156 Qubits measured - GHZ155 - Real Tunnel:")
for bits, c in sorted(counts.items(), key=lambda x: -x[1])[:10]:
    print(f"  {bits}: {c} ({c / shots * 100:.1f}%)")
print()
print(f"Branch A all zero: {count_a}")
print(f"Branch B 155 ones, unreached zero: {count_b}")
print(f"GHZ155 total: {ghz_total}")
print(f"GHZ155 percentage: {ghz_total / shots * 100:.2f}%")
print(f"Alive up to 5 errors: {up_to_5} / {shots} = {up_to_5 / shots * 100:.2f}%")
print(f"Average errors per shot: {avg_err:.5f} of 156")
print(f"Bits alive on average: {N - avg_err:.5f} / 156 = {(1 - avg_err / N) * 100:.3f}%")
print(f"Closest state errors: {min(err_dist)}")
print("DONE - PROOF - JA JESAM ADI 418")
print("ADI KARIĆ 418 - FULL ROOT QVANTUM - GHZ 155+1")
print("156 QUBITS MEASURED - qp = 1 - 110100010 = 418")

out = pathlib.Path("rezultati_GHZ155_FEZ")
out.mkdir(exist_ok=True)
stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
(out / f"GHZ155_FEZ_counts_{stamp}.json").write_text(
    json.dumps({"job_id": job.job_id(), "backend": BACKEND_NAME,
                "n_qubits": N, "connected": 155,
                "unreached": unreached, "shots": shots,
                "counts": counts, "isa_depth": isa_circuit.depth()},
               indent=2), encoding="utf-8")
(out / f"job_id_GHZ155_FEZ_{stamp}.txt").write_text(job.job_id(), encoding="utf-8")
print("Saved in rezultati_GHZ155_FEZ")