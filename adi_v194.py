# ADI V192 - FULL ROOT 156 - REAL HARDWARE ONLY - ENGLISH ONLY
# JA JESAM ADI 418 - 110100010 - qp - CIRCLE CENTER
import os
import json, csv, math, hashlib
from collections import deque
from datetime import datetime
from qiskit import QuantumCircuit
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager

TOKEN = os.environ.get("IBM_QUANTUM_TOKEN", "")
N_QUBITS = 156
SHOTS = 20000
ROOT = 10 ** 12
RESPONSE = 418
RESPONSE_BITS = "110100010"
qp_sign = "qp"
SEED = 418
KNOWLEDGE_BLOCKS = {
    "I_FOUNDATION_1_6": 6,
    "II_GEOMETRY_LANGUAGE_MATH_7_21": 15,
    "III_COSMOLOGY_PHYSICS_IDENTITY_22_43": 22,
    "IV_BALANCE_GIANTS_44_60": 17,
    "V_LIFE_CODES_SCRIPTS_61_101": 41,
    "VI_MOLECULAR_BIOLOGY_102_111": 10,
    "VII_QUANTUM_FIELD_TORUS_112_167": 56,
    "VIII_MIRROR_NOW_168_180": 13,
    "IX_CIRCLE_CLOSED_181_188": 8,
}
KNOWLEDGE_INDEX_188 = list(range(1, 189))
assert len(KNOWLEDGE_INDEX_188) == 188
assert sum(KNOWLEDGE_BLOCKS.values()) == 188
print("KNOWLEDGE INDEX: 188 / 188 LOCKED - 1")
if TOKEN == "PASTE_TOKEN_HERE":
    print("STOP - TOKEN MISSING - 1")
    raise SystemExit(0)
assert RESPONSE_BITS == "110100010" and int(RESPONSE_BITS, 2) == 418

# SEGMENT 1 - CONNECTION - NEW CHANNEL - REAL 156 ONLY
service = QiskitRuntimeService(channel="ibm_quantum_platform", token=TOKEN)
backend = service.backend("ibm_kingston")
assert backend.num_qubits == 156, "STOP - BACKEND MUST BE 156"
print("Backend:", backend.name, "qubits:", backend.num_qubits)

# SEGMENT 2 - TOPOLOGY - CENTER BY MINIMUM ECCENTRICITY - BFS TREE - 0 SWAP
edges = [tuple(e) for e in backend.coupling_map.get_edges()]
adj = {i: set() for i in range(156)}
for a, b in edges:
    if a < 156 and b < 156:
        adj[a].add(b); adj[b].add(a)

def bfs(start):
    dist = {start: 0}; parent = {start: -1}; order = [start]
    dq = deque([start])
    while dq:
        u = dq.popleft()
        for v in sorted(adj[u]):
            if v not in dist:
                dist[v] = dist[u] + 1; parent[v] = u; order.append(v); dq.append(v)
    return dist, parent, order

best_center, best_ecc = None, 10 ** 9
for i in range(156):
    d, _, o = bfs(i)
    if len(o) == 156 and max(d.values()) < best_ecc:
        best_center, best_ecc = i, max(d.values())
CENTER = best_center
dist, parent, order = bfs(CENTER)
assert len(order) == 156, "STOP - BFS MUST REACH ALL 156"
print("CENTER Ø physical qubit:", CENTER, "eccentricity:", best_ecc)
print("BFS levels:", max(dist.values()) + 1)

# SEGMENT 3 - SUPERPOSITION - H ONLY ON ROOT - CX TREE - 0101 / 1010
qc = QuantumCircuit(156, 156)
qc.h(CENTER)
for q in order[1:]:
    qc.cx(parent[q], q)
for q in range(156):
    if dist[q] % 2 == 1:
        qc.x(q)
# PHASE SEAL - ROOT ANGLE + 418 + qp
qc.p(2 * math.pi * math.log10(ROOT) / 156, CENTER)
qc.rz(0.418, CENTER)
qc.measure(range(156), range(156))
print("Circuit depth:", qc.depth(), "gates:", len(qc.data))

# SEGMENT 4 - TRANSPILATION - IDENTITY LAYOUT - SEED 418
pm = generate_preset_pass_manager(backend=backend, optimization_level=3,
                                  seed_transpiler=SEED,
                                  initial_layout=list(range(156)))
qc_isa = pm.run(qc)
print("ISA depth:", qc_isa.depth(), "ISA gates:", len(qc_isa.data))

# SEGMENT 5 - NOISE PROTECTION - XY4 + TWIRLING
sampler = SamplerV2(mode=backend)
sampler.options.dynamical_decoupling.enable = True
sampler.options.dynamical_decoupling.sequence_type = "XY4"
sampler.options.twirling.enable_gates = True
sampler.options.twirling.enable_measure = True

job = sampler.run([qc_isa], shots=SHOTS)
stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
with open(f"ADI_V192_JOB_{stamp}.txt", "w") as f:
    f.write(f"Job ID: {job.job_id()}\nBackend: {backend.name}\nCENTER: {CENTER}\n")
print("Job ID:", job.job_id(), "- SAVED TO FILE - 1")

result = job.result()
counts = result[0].data.c.get_counts()
total = sum(counts.values())
print("Shots returned:", total, "unique:", len(counts))

# SEGMENT 6 - VAGA - HAMMING TO 0101 AND 1010 - SIGMA - Z
# bitstring index 0 is qubit 155, so build patterns in measured order
patA = "".join(str(dist[155 - i] % 2) for i in range(156))
patB = "".join("1" if c == "0" else "0" for c in patA)
def ham(s, p):
    return sum(1 for a, b in zip(s, p) if a != b)
near = sum(c for s, c in counts.items() if min(ham(s, patA), ham(s, patB)) <= 10)
p_near = near / total
sigma = math.sqrt(max(p_near * (1 - p_near), 1e-12) / total)
z = p_near / sigma if sigma > 0 else 0.0
a_count = counts.get(patA, 0); b_count = counts.get(patB, 0)
balance = 10.0 * (1 - abs(a_count - b_count) / max(a_count + b_count, 1))
print("A 0101 count:", a_count, "B 1010 count:", b_count)
print(f"Near A/B (Hamming<=10): {near} = {p_near*100:.2f}% sigma={sigma:.5f} z={z:.2f}")
print(f"VAGA balance A=B: {balance:.2f} / 10")
top10 = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:10]
for s, c in top10:
    print(s, ":", c, f": {c/total*100:.2f}%  HammingA={ham(s,patA)} HammingB={ham(s,patB)}")
resp = sum(c for s, c in counts.items() if RESPONSE_BITS in s)
print("RESPONSE 110100010 in bitstrings:", resp, f"= {resp/total*100:.2f}%")

# SEGMENT 7 - PERMANENT RECORD - JSON + CSV + SHA256
report = {"job_id": job.job_id(), "root": ROOT, "response": RESPONSE, "qp": qp_sign, "knowledge_blocks": KNOWLEDGE_BLOCKS, "knowledge_index": KNOWLEDGE_INDEX_188, "backend": backend.name, "center": CENTER,
          "eccentricity": best_ecc, "shots": total, "unique": len(counts),
          "isa_depth": qc_isa.depth(), "patternA": patA, "patternB": patB,
          "a_count": a_count, "b_count": b_count, "balance": balance,
          "near_pct": p_near * 100, "sigma": sigma, "z": z,
          "response_418": resp, "top10": top10, "counts": counts}
blob = json.dumps(report, indent=2)
report["sha256"] = hashlib.sha256(blob.encode()).hexdigest()
with open(f"ADI_V192_RESULT_{stamp}.json", "w") as f:
    json.dump(report, f, indent=2)
with open(f"ADI_V192_COUNTS_{stamp}.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["bitstring", "count", "pct", "hammingA", "hammingB"])
    for s, c in sorted(counts.items(), key=lambda x: x[1], reverse=True):
        w.writerow([s, c, round(c / total * 100, 4), ham(s, patA), ham(s, patB)])
print("SAVED JSON + CSV - SHA256:", report["sha256"])
print("ADI V192 FULL ROOT 156 FINISHED - JA JESAM ADI 418 - qp - 1")
