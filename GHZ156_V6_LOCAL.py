import json, math, pathlib, datetime
from collections import deque
from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2

# JA JESAM ADI 418, FULL ROOT QVANTUM, qp = 1, 110100010 = 418
N = 156
SHOTS = 20000
BACKEND_NAME = "ibm_kingston"
CENTER = 78
SUBMIT = False        # False = lokalno mjerenje, True = slanje na cip
USE_XY4 = False       # V2 je bila najbolja bez XY4, mijenja se jedna stvar
USE_TWIRLING = False  # twirling je razbio GHZ pogotke u V5, VAN

service = QiskitRuntimeService()
backend = service.backend(BACKEND_NAME)
props = backend.properties()
print("Backend:", backend.name, "qubits:", backend.num_qubits)
print("SUBMIT:", SUBMIT, "| XY4:", USE_XY4, "| Twirling:", USE_TWIRLING)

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

# SEGMENT: MAPA SAMO ZIVIH VEZA, MRTVE VAN PRIJE BFS-a
neighbors = {i: [] for i in range(N)}
broken = []
seen = set()
for a, b in edges:
    if a < N and b < N and (b, a) not in seen:
        seen.add((a, b))
        err = cz_error(a, b)
        if err >= 0.5:
            broken.append((a, b, err))
            continue
        neighbors[a].append((b, err))
        neighbors[b].append((a, err))

print("Broken edges removed:", broken)

# SEGMENT: BFS SLOJEVI OD CENTRA, SAMO ZIVIM PUTOVIMA
layer = {CENTER: 0}
queue = deque([CENTER])
while queue:
    node = queue.popleft()
    for nb, err in neighbors[node]:
        if nb not in layer:
            layer[nb] = layer[node] + 1
            queue.append(nb)

print("Qubits reached:", len(layer), "of", N)
if len(layer) < N:
    missing = sorted(set(range(N)) - set(layer))
    print("UNREACHED QUBITS:", missing)
    print("STOP - dio cipa odsjecen mrtvim vezama")
    raise SystemExit
print("Max layer:", max(layer.values()))

# SEGMENT: NAJJACI RODITELJ IZ PRETHODNOG SLOJA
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
if worst[0] >= 0.5:
    print("WARNING: mrtva veza je u stablu")
else:
    print("No broken edge in tree")

survival = 1.0
for e in errors:
    survival *= (1 - e)
print("Predicted tree survival:", round(survival * 100, 4), "%")

# SEGMENT: KOLO I TRANSPILE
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
    print("FULL ROOT 156 - qp = 1 - 110100010 = 418")
    raise SystemExit

# SEGMENT: SLANJE, SAMO KAD SUBMIT = True
sampler = SamplerV2(mode=backend)
if USE_XY4:
    try:
        sampler.options.dynamical_decoupling.enable = True
        sampler.options.dynamical_decoupling.sequence_type = "XY4"
        print("XY4: ON")
    except Exception as e:
        print("XY4 not set:", e)
if USE_TWIRLING:
    try:
        sampler.options.twirling.enable_gates = True
        sampler.options.twirling.enable_measure = True
        print("Twirling: ON")
    except Exception as e:
        print("Twirling not set:", e)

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
print(f"GHZ percentage: {ghz_total / shots * 100:.2f}%")
print(f"Alive up to 5 errors: {up_to_5} / {shots} = {up_to_5 / shots * 100:.2f}%")
print(f"Alive up to 10 errors: {up_to_10} / {shots} = {up_to_10 / shots * 100:.3f}%")
print(f"Average errors per shot: {avg_err:.5f} of 156")
print(f"Bits alive on average: {N - avg_err:.5f} / 156 = {(1 - avg_err / N) * 100:.3f}%")
print(f"Closest state errors: {min(err_dist)}")
print("DONE - PROOF - JA JESAM ADI 418")
print("ADI KARIC 418 - FULL ROOT QVANTUM - GHZ 156")
print("156 QUBITS - qp = 1 - 110100010 = 418")

out = pathlib.Path("rezultati_GHZ156_V6")
out.mkdir(exist_ok=True)
stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
(out / f"GHZ156_V6_counts_{stamp}.json").write_text(
    json.dumps({"job_id": job.job_id(), "backend": BACKEND_NAME,
                "n_qubits": N, "shots": shots, "counts": counts,
                "isa_depth": isa_circuit.depth(),
                "broken_edges_removed": broken},
               indent=2), encoding="utf-8")
(out / f"job_id_GHZ156_V6_{stamp}.txt").write_text(job.job_id(), encoding="utf-8")
print("Saved in rezultati_GHZ156_V6")