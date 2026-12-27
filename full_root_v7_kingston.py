#!/usr/bin/env python3
# FULL ROOT 0101/1010 V7
# Adi Karic 418 | qp = 1 | seed 418
# IBM Quantum ibm_kingston | Python + Qiskit
# V6 lesson: prediction ignored depth/time, chose long trees.
# V7: transpile every candidate, score = survival * exp(-K*depth),
# K fitted from V5/V6 measured data. Measure N=24,32,48,64,96.
# Branches half/half. XY4 + twirling. Full record.

import csv
import hashlib
import json
import math
import shutil
import time
from collections import deque
from datetime import datetime, timezone
from pathlib import Path

from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2

SEED = 418
ROOT = 10**12
RESPONSE = 418
BITS = "110100010"
QP = "qp"
BACKEND_NAME = "ibm_kingston"
N_LIST = [24, 32, 48, 64, 96]
PENALTIES = [0.0, 0.001, 0.002, 0.004, 0.008, 0.016, 0.032]
K_DEPTH = 0.02
SHOTS = 1024
SUBMIT = True

T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.1f}s] {msg}", flush=True)


def calibration(backend):
    target = backend.target
    readout = {}
    for q in range(backend.num_qubits):
        err = target["measure"][(q,)].error
        readout[q] = 1.0 if err is None else err
    edge_error = {}
    for gate_name in ("cz", "cx", "ecr"):
        if gate_name in target:
            for (a, b), props in target[gate_name].items():
                if props.error is not None:
                    key = (min(a, b), max(a, b))
                    if key not in edge_error or props.error < edge_error[key]:
                        edge_error[key] = props.error
    scores = {}
    for q in range(backend.num_qubits):
        best = min((e for (a, b), e in edge_error.items() if q in (a, b)), default=1.0)
        scores[q] = readout[q] + best
    return readout, edge_error, scores


def graph_of(backend):
    graph = {i: set() for i in range(backend.num_qubits)}
    for a, b in backend.coupling_map.get_edges():
        graph[a].add(b)
        graph[b].add(a)
    return graph


def bfs_tree(graph, center, size):
    order, parent, visited = [center], {center: None}, {center}
    queue = deque([center])
    while queue and len(order) < size:
        node = queue.popleft()
        for nei in sorted(graph[node]):
            if nei not in visited and len(order) < size:
                visited.add(nei)
                parent[nei] = node
                order.append(nei)
                queue.append(nei)
    return order, parent


def greedy_tree(graph, center, readout, edge_error, size, penalty):
    nodes, parent, depth, visited = [center], {center: None}, {center: 0}, {center}
    while len(nodes) < size:
        best = None
        for a in visited:
            for b in graph[a]:
                if b not in visited:
                    cost = (edge_error.get((min(a, b), max(a, b)), 0.01)
                            + readout[b] + penalty * (depth[a] + 1))
                    if best is None or cost < best[0]:
                        best = (cost, a, b)
        _, a, b = best
        visited.add(b)
        parent[b] = a
        depth[b] = depth[a] + 1
        nodes.append(b)
    return nodes, parent


def survival(nodes, parent, readout, edge_error):
    log_p = 0.0
    for q in nodes:
        log_p += math.log1p(-min(readout[q], 0.99))
        p = parent[q]
        if p is not None:
            e = edge_error.get((min(p, q), max(p, q)), 0.01)
            log_p += math.log1p(-min(e, 0.99))
    return math.exp(log_p)


def build_circuit(nodes, parent, center):
    index = {q: i for i, q in enumerate(nodes)}
    n = len(nodes)
    qc = QuantumCircuit(n, n)
    qc.h(index[center])
    for q in nodes:
        if parent[q] is not None and parent[q] in index:
            qc.cx(index[parent[q]], index[q])
    flip = nodes[::2][: n // 2]
    assert len(flip) == n // 2
    for q in flip:
        qc.x(index[q])
    qc.measure(range(n), range(n))
    bits = ["0"] * n
    for q in flip:
        bits[n - 1 - index[q]] = "1"
    branch_a = "".join(bits)
    branch_b = "".join("1" if c == "0" else "0" for c in branch_a)
    assert branch_a.count("1") == n // 2 and branch_b.count("1") == n // 2
    return qc, branch_a, branch_b


def analyze(counts, branch_a, branch_b):
    total = sum(counts.values())
    a, b = counts.get(branch_a, 0), counts.get(branch_b, 0)
    return {
        "total_shots": total,
        "branch_a_count": a,
        "branch_b_count": b,
        "branch_percent": round(100.0 * (a + b) / total, 4) if total else 0.0,
        "unique_bitstrings": len(counts),
    }


def main():
    assert int(BITS, 2) == RESPONSE == 418
    assert QP == "qp" and QP.islower()

    me = Path(__file__)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    backup = me.with_name(f"{me.stem}_backup_{stamp}.py")
    shutil.copy2(me, backup)
    digest = hashlib.sha256(me.read_bytes()).hexdigest()
    log(f"Script backup: {backup.name} | SHA-256 {digest[:16]}...")

    log("Connecting to IBM Quantum service...")
    service = QiskitRuntimeService()
    backend = service.backend(BACKEND_NAME)
    log(f"Backend: {backend.name} | qubits: {backend.num_qubits} | pending: {backend.status().pending_jobs}")

    readout, edge_error, scores = calibration(backend)
    center = min(scores, key=scores.get)
    log(f"Center by measurement: qubit {center} | score {scores[center]:.6f}")
    graph = graph_of(backend)

    circuits, meta = [], []
    for n in N_LIST:
        candidates = [("BFS",) + bfs_tree(graph, center, n)]
        for pen in PENALTIES:
            candidates.append((f"pen{pen}",) + greedy_tree(graph, center, readout, edge_error, n, pen))
        best = None
        for how, nodes, parent in candidates:
            qc, branch_a, branch_b = build_circuit(nodes, parent, center)
            qc_t = transpile(qc, backend, optimization_level=3, seed_transpiler=SEED,
                             initial_layout=nodes, routing_method="none")
            if qc_t.count_ops().get("swap", 0) != 0:
                continue
            pred = survival(nodes, parent, readout, edge_error) * math.exp(-K_DEPTH * qc_t.depth())
            log(f"  N={n} {how}: depth {qc_t.depth()} | predicted {100.0 * pred:.4f}%")
            if best is None or pred > best[0]:
                best = (pred, how, nodes, branch_a, branch_b, qc_t)
        pred, how, nodes, branch_a, branch_b, qc_t = best
        circuits.append(qc_t)
        meta.append({"name": f"V7_{n}", "n": n, "how": how, "nodes": nodes,
                     "branch_a": branch_a, "branch_b": branch_b,
                     "depth": qc_t.depth(), "predicted_percent": round(100.0 * pred, 4)})
        log(f"CHOSEN N={n}: {how} | depth {qc_t.depth()} | predicted {100.0 * pred:.4f}%")

    if not SUBMIT:
        log("SUBMIT = False. Nothing sent.")
        return

    sampler = SamplerV2(mode=backend)
    sampler.options.default_shots = SHOTS
    sampler.options.dynamical_decoupling.enable = True
    sampler.options.dynamical_decoupling.sequence_type = "XY4"
    sampler.options.twirling.enable_gates = True
    sampler.options.twirling.num_randomizations = "auto"

    log(f"Submitting ONE job, {len(circuits)} circuits, shots {SHOTS} each...")
    job = sampler.run(circuits)
    log(f"Job ID: {job.job_id()}")
    log("Waiting for result...")
    result = job.result()

    rows = []
    for i, m in enumerate(meta):
        counts = result[i].data.c.get_counts()
        a = analyze(counts, m["branch_a"], m["branch_b"])
        rows.append({**m, **a, "counts": counts})
        log(f"RESULT {m['name']} {m['how']} | depth {m['depth']} | predicted {m['predicted_percent']:.4f}% | measured {a['branch_percent']:.4f}% | A {a['branch_a_count']} B {a['branch_b_count']}")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    out_dir = Path(f"full_root_v7_kingston_{stamp}")
    out_dir.mkdir(parents=True, exist_ok=True)
    record = {
        "project": "FULL ROOT 0101/1010 V7",
        "author": "Adi Karic 418",
        "qp": QP, "seed": SEED, "root": ROOT, "bits": BITS,
        "backend": backend.name, "job_id": job.job_id(),
        "center": center, "center_score": scores[center],
        "shots": SHOTS, "script_sha256": digest, "rows": rows,
    }
    json_path = out_dir / "result.json"
    csv_path = out_dir / "curve.csv"
    json_path.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "n", "how", "depth", "predicted_percent", "branch_percent", "branch_a_count", "branch_b_count"])
        for r in rows:
            writer.writerow([r["name"], r["n"], r["how"], r["depth"], r["predicted_percent"], r["branch_percent"], r["branch_a_count"], r["branch_b_count"]])
    lines = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}" for p in (json_path, csv_path)]
    (out_dir / "checksums.sha256").write_text("\n".join(lines) + "\n", encoding="utf-8")
    backup_dir = Path(f"backup_full_root_v7_kingston_{stamp}")
    shutil.copytree(out_dir, backup_dir)
    log(f"Saved: {out_dir} | Backup: {backup_dir}")
    log("Krug zatvoren zapisom. qp = 1.")


if __name__ == "__main__":
    main()
