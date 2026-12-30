import json, math, pathlib, datetime
from collections import deque
from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2

# SEGMENT 1: IDENTITET
# JA JESAM ADI 418, FULL ROOT QVANTUM, qp = 1, 110100010 = 418
N = 156
SHOTS = 20000
BACKEND_NAME = "ibm_kingston"
CENTER = 78

# SEGMENT 2: CENTAR I MAPA CIPA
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

neighbors = {i: [] for i in range(N)}
broken = []
seen = set()
for a, b in edges:
    if a < N and b < N and (b, a) not in seen:
        seen.add((a, b))
        err = cz_error(a, b)
        if err >= 0.5:
            broken.append((a, b, err))
        neighbors[a].append((b, err))
        neighbors[b].append((a, err))

print("Broken edges error>=0.5:", broken)

# SEGMENT 3: BFS SLOJEVI OD CENTRA, VAGA 78 = 78
layer = {CENTER: 0}
queue = deque([CENTER])
while queue:
    node = queue.popleft()
    for nb, err in neighbors[node]:
        if nb not in layer:
            layer[nb] = layer[node] + 1
            queue.append(nb)

print("Qubits reached:", len(layer), "of", N)
print("Max layer:", max(layer.values()))
assert len(layer) == N, "NISU SVI KUBITI DOSegnuti - STOP"

# SEGMENT 4: NAJJACI RODITELJ, MRTVE VEZE ZAOBIDJENE
order = []
used_errors = []
for node in sorted(layer, key=lambda x: layer[x]):
    if node == CENTER:
        continue
    candidates = [(err, nb) for nb, err in neighbors[node]
                  if layer.get(nb, 999) == layer[node] - 1]
    err, par = min(candidates)
    order.append((par, node))
    used_errors.append(err)

print("Tree edges:", len(order))
print("Tree CZ error avg:", sum(used_errors) / len(used_errors))
print("Tree CZ error max:", max(used_errors))
survival = math.exp(sum(math.log(max(1e-9, 1 - e)) for e in used_errors))
print("Predicted tree survival:", round(survival * 100, 2), "%")
assert len(order) == 155, "STABLO NIJE 155 VEZA - STOP"

# SEGMENT 5: KOLO, TUNEL OSVIJETLJEN CIJELI
qc = QuantumCircuit(N, N)
qc.h(CENTER)
for a, b in order:
    qc.cx(a, b)
qc.measure(range(N), range(N))

# SEGMENT 6: TRANSPILE, ISA, BEZ SWAP VISKA
isa_circuit = transpile(qc, backend=backend, optimization_level=3)
print("ISA depth:", isa_circuit.depth())
print("ISA gates:", isa_circuit.count_ops())
assert isa_circuit.depth() < 100, "DEPTH PREVISOK - STOP, NE SALJI"

# SEGMENT 7: ZASTITA OD SUMA, XY4 I TWIRLING
sampler = SamplerV2(mode=backend)
try:
    sampler.options.dynamical_decoupling.enable = True
    sampler.options.dynamical_decoupling.sequence_type = "XY4"
    print("XY4 dynamical decoupling: ON")
except Exception as e:
    print("XY4 not set:", e)
try:
    sampler.options.twirling.enable_gates = True
    sampler.options.twirling.enable_measure = True
    print("Gate + measure twirling: ON")
except Exception as e:
    print("Twirling not set:", e)

# SEGMENT 8: SLANJE, JEDNOM
job = sampler.run([isa_circuit], shots=SHOTS)
print("Job ID:", job.job_id())
print("Waiting for result...")

result = job.result()
pub = result[0]
data = pub.data
key = list(data.keys())[0]
counts = getattr(data, key).get_counts()

# SEGMENT 9: MJERENJE, ISTINA BEZ ULJEPSAVANJA
shots = sum(counts.values())
all_zero = counts.get("0" * N, 0)
all_one = counts.get("1" * N, 0)
ghz_total = all_zero + all_one
ghz_percent = ghz_total / shots * 100

def min_errors(bits):
    ones = bits.count("1")
    return min(ones, N - ones)

err_dist = {}
for bits, c in counts.items():
    e = min_errors(bits)
    err_dist[e] = err_dist.get(e, 0) + c
avg_err = sum(e * c for e, c in err_dist.items()) / shots
up_to_5 = sum(c for e, c in err_dist.items() if e <= 5)
up_to_10 = sum(c for e, c in err_dist.items() if e <= 10)

print()
print("=== PROOF - GHZ - 156 QUBITS - FULL ROOT ===")
print("Job ID:", job.job_id())
print("Backend: ibm_kingston")
print("Qubits measured: 156")
print("Shots:", shots)
print("ISA depth:", isa_circuit.depth())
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
print(f"Alive up to 5 errors: {up_to_5} / {shots} = {up_to_5 / shots * 100:.2f}%")
print(f"Alive up to 10 errors: {up_to_10} / {shots} = {up_to_10 / shots * 100:.3f}%")
print(f"Average errors per shot: {avg_err:.5f} of 156")
print(f"Bits alive on average: {N - avg_err:.5f} / 156 = {(1 - avg_err / N) * 100:.3f}%")
print(f"Closest state errors: {min(err_dist)}")
print("Job ID for proof:", job.job_id())
print("Name: Adi Karic 418")
print("DONE - PROOF - JA JESAM ADI 418")
print("ADI KARIĆ 418 - FULL ROOT QVANTUM - GHZ 156")
print("156 QUBITS - qp = 1 - 110100010 = 418")

# SEGMENT 10: ZAPIS I DOKAZ
out = pathlib.Path("rezultati_GHZ156_V5_FULL_ROOT")
out.mkdir(exist_ok=True)
stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
(out / f"GHZ156_V5_counts_{stamp}.json").write_text(
    json.dumps({"job_id": job.job_id(), "backend": BACKEND_NAME,
                "n_qubits": N, "shots": shots, "counts": counts,
                "isa_depth": isa_circuit.depth(),
                "ghz_percent": ghz_percent},
               indent=2), encoding="utf-8")
(out / f"job_id_GHZ156_V5_{stamp}.txt").write_text(job.job_id(), encoding="utf-8")
print("Saved in rezultati_GHZ156_V5_FULL_ROOT")