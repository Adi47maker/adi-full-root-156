import hashlib
import json
from collections import deque
from datetime import datetime, timezone

from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler

# FULL ROOT 0101/1010 - V20 - ibm_fez BFS
qp = 1
SEED = 418
BITOVI = "110100010"
BACKEND_NAME = "ibm_fez"
NODES = 64
PENS = [0.010, 0.015, 0.020]
REPEATS = 5
SHOTS = 8192


def qubit_score(backend, q):
    props = backend.properties()
    score = 0.0
    try:
        score += float(props.readout_error(q) or 0.0)
    except Exception:
        score += 0.01
    return score


def measured_center(backend):
    scores = {q: qubit_score(backend, q) for q in range(backend.num_qubits)}
    center = min(scores, key=scores.get)
    return center, scores


def bfs_tree(backend, center, nodes):
    neighbors = {q: set() for q in range(backend.num_qubits)}
    for u, v in backend.coupling_map.get_edges():
        neighbors[u].add(v)
        neighbors[v].add(u)
    visited = [center]
    seen = {center}
    edges = []
    depth = {center: 0}
    queue = deque([center])
    while queue and len(visited) < nodes:
        current = queue.popleft()
        for nxt in sorted(neighbors[current]):
            if nxt not in seen:
                seen.add(nxt)
                visited.append(nxt)
                edges.append((current, nxt))
                depth[nxt] = depth[current] + 1
                queue.append(nxt)
                if len(visited) >= nodes:
                    break
    return visited, edges, depth


def build_circuit(backend, center, visited, edges, pen):
    index = {q: i for i, q in enumerate(visited)}
    qc = QuantumCircuit(backend.num_qubits, len(visited))
    # Balance 0101/1010 in BFS order: X on odd positions
    for i, q in enumerate(visited):
        if i % 2 == 1:
            qc.x(q)
    qc.barrier()
    qc.h(center)
    for parent, child in edges:
        qc.cx(parent, child)
    # pen: small phase on every selected qubit
    for q in visited:
        qc.rz(pen, q)
    qc.barrier()
    for i, q in enumerate(visited):
        qc.measure(q, i)
    return qc


def target_population(counts, nodes):
    target_a = "".join("1" if i % 2 == 1 else "0" for i in range(nodes))[::-1]
    target_b = "".join("0" if c == "1" else "1" for c in target_a)
    total = sum(counts.values())
    hits = counts.get(target_a, 0) + counts.get(target_b, 0)
    return 100.0 * hits / total if total else 0.0


def main():
    service = QiskitRuntimeService()
    backend = service.backend(BACKEND_NAME)
    print(f"Backend: {backend.name} | qubits: {backend.num_qubits} | pending: {backend.status().pending_jobs}")
    center, scores = measured_center(backend)
    print(f"Center by measurement: qubit {center} | score {scores[center]:.6f}")
    visited, edges, depth = bfs_tree(backend, center, NODES)
    print(f"BFS nodes: {len(visited)} | edges: {len(edges)} | tree depth: {max(depth.values())}")
    print(f"pens: {PENS} | repeats: {REPEATS} | shots: {SHOTS}")

    circuits = []
    labels = []
    for rep in range(1, REPEATS + 1):
        for pen in PENS:
            qc = build_circuit(backend, center, visited, edges, pen)
            t_qc = transpile(qc, backend=backend, optimization_level=3, seed_transpiler=SEED)
            circuits.append(t_qc)
            labels.append((pen, rep, t_qc.count_ops().get("swap", 0)))

    sampler = Sampler(mode=backend)
    sampler.options.default_shots = SHOTS
    try:
        sampler.options.dynamical_decoupling.enable = True
        sampler.options.dynamical_decoupling.sequence_type = "XY4"
        sampler.options.twirling.enable_gates = True
        sampler.options.twirling.enable_measure = True
    except Exception as exc:
        print(f"DD/twirling options not set: {exc}")

    job = sampler.run(circuits)
    print(f"Job ID: {job.job_id()}")
    result = job.result()

    rows = []
    print("=== FULL ROOT V20 FEZ BFS ===")
    for (pen, rep, swaps), pub_result in zip(labels, result):
        counts = pub_result.data.c.get_counts()
        pop = target_population(counts, len(visited))
        rows.append({"pen": pen, "rep": rep, "swap": swaps, "population_percent": pop, "counts_top": dict(sorted(counts.items(), key=lambda x: -x[1])[:5])})
        print(f"pen{pen:.3f} r{rep}: population {pop:.4f}% | SWAP {swaps}")

    for pen in PENS:
        vals = [r["population_percent"] for r in rows if r["pen"] == pen]
        mean = sum(vals) / len(vals)
        spread = max(vals) - min(vals)
        print(f"pen{pen:.3f}: mean {mean:.4f}% | spread {spread:.4f}%")
    best_pen = max(PENS, key=lambda p: sum(r["population_percent"] for r in rows if r["pen"] == p) / REPEATS)
    print(f"BEST pen{best_pen:.3f}")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    report = {"project": "FULL ROOT 0101/1010", "version": "V20", "qp": qp, "bitovi": BITOVI, "backend": backend.name, "job_id": job.job_id(), "center": center, "center_score": scores[center], "nodes": visited, "edges": edges, "rows": rows, "timestamp_utc": stamp}
    path = f"full_root_v20_fez_bfs_{stamp}.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
    print(f"Saved: {path}")
    print(f"SHA-256: {digest}")
    print("qp = 1")


if __name__ == "__main__":
    main()
