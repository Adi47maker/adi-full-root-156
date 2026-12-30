#!/usr/bin/env python3
# FULL ROOT 0101/1010 V4
# Adi Karic 418 | qp = 1 | seed 418
# IBM Quantum 156-qubit chips | Python + Qiskit
# Measures ifz (ibm_fez) AND every other operational 156-qubit chip.
# Each chip: own center by calibration, suspect BFS nodes 21-24,
# BFS24 vs BEST24/32/48 in one job per chip. Branches half/half.
# XY4 + twirling. Job ID, JSON, CSV, SHA-256, backup per chip.

import csv
import hashlib
import json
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
qp = "qp"
FIRST_BACKEND = "ibm_fez"  # ifz first, then the rest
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


def bfs_order(graph, center):
    order, parent, visited = [center], {center: None}, {center}
    queue = deque([center])
    while queue:
        node = queue.popleft()
        for nei in sorted(graph[node]):
            if nei not in visited:
                visited.add(nei)
                parent[nei] = node
                order.append(nei)
                queue.append(nei)
    return order, parent


def best_tree(graph, center, readout, edge_error, size):
    nodes, parent, visited = [center], {center: None}, {center}
    while len(nodes) < size:
        best = None
        for a in visited:
            for b in graph[a]:
                if b not in visited:
                    cost = edge_error.get((min(a, b), max(a, b)), 0.01) + readout[b]
                    if best is None or cost < best[0]:
                        best = (cost, a, b)
        _, a, b = best
        visited.add(b)
        parent[b] = a
        nodes.append(b)
    return nodes, parent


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


def run_backend(service, name, digest):
    log(f"=== CHIP {name} ===")
    backend = service.backend(name)
    log(f"Backend: {backend.name} | qubits: {backend.num_qubits} | pending: {backend.status().pending_jobs}")
    assert backend.num_qubits == 156

    readout, edge_error, scores = calibration(backend)
    center = min(scores, key=scores.get)
    log(f"Center by measurement: qubit {center} | score {scores[center]:.6f}")

    graph = graph_of(backend)
    order, bfs_parent = bfs_order(graph, center)
    assert len(order) == 156

    log("Suspect BFS nodes 21-24:")
    for pos in range(20, 24):
        q = order[pos]
        p = bfs_parent[q]
        e = edge_error.get((min(p, q), max(p, q)), None)
        log(f"  position {pos + 1}: qubit {q} | parent {p} | readout {readout[q]:.6f} | edge error {e}")

    plan = [("BFS24", order[:24], bfs_parent)]
    for size in (24, 32, 48):
        nodes, parent = best_tree(graph, center, readout, edge_error, size)
        plan.append((f"BEST{size}", nodes, parent))

    circuits, meta = [], []
    for cname, nodes, parent in plan:
        qc, branch_a, branch_b = build_circuit(nodes, parent, center)
        qc_t = transpile(qc, backend, optimization_level=3, seed_transpiler=SEED,
                         initial_layout=nodes, routing_method="none")
        assert qc_t.count_ops().get("swap", 0) == 0
        circuits.append(qc_t)
        meta.append({"name": cname, "n": len(nodes), "nodes": nodes,
                     "branch_a": branch_a, "branch_b": branch_b, "depth": qc_t.depth()})
        log(f"{name} {cname}: N={len(nodes)} | depth {qc_t.depth()} | SWAP 0")

    if not SUBMIT:
        log("SUBMIT = False. Nothing sent.")
        return None

    sampler = SamplerV2(mode=backend)
    sampler.options.default_shots = SHOTS
    sampler.options.dynamical_decoupling.enable = True
    sampler.options.dynamical_decoupling.sequence_type = "XY4"
    sampler.options.twirling.enable_gates = True
    sampler.options.twirling.num_randomizations = "auto"

    log(f"Submitting to {name}, {len(circuits)} circuits, shots {SHOTS} each...")
    job = sampler.run(circuits)
    log(f"Job ID {name}: {job.job_id()}")
    result = job.result()

    rows = []
    for i, m in enumerate(meta):
        counts = result[i].data.c.get_counts()
        a = analyze(counts, m["branch_a"], m["branch_b"])
        rows.append({**m, **a, "counts": counts})
        log(f"RESULT {name} {m['name']} | depth {m['depth']} | branch_percent {a['branch_percent']:.4f} | A {a['branch_a_count']} B {a['branch_b_count']}")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    out_dir = Path(f"full_root_v4_{name}_{stamp}")
    out_dir.mkdir(parents=True, exist_ok=True)
    record = {
        "project": "FULL ROOT 0101/1010 V4",
        "author": "Adi Karic 418",
        "qp": qp, "seed": SEED, "root": ROOT, "bits": BITS,
        "backend": backend.name, "job_id": job.job_id(),
        "center": center, "center_score": scores[center],
        "shots": SHOTS, "script_sha256": digest, "rows": rows,
    }
    json_path = out_dir / "result.json"
    csv_path = out_dir / "curve.csv"
    json_path.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["backend", "name", "n", "depth", "branch_percent", "branch_a_count", "branch_b_count"])
        for r in rows:
            writer.writerow([name, r["name"], r["n"], r["depth"], r["branch_percent"], r["branch_a_count"], r["branch_b_count"]])
    lines = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}" for p in (json_path, csv_path)]
    (out_dir / "checksums.sha256").write_text("\n".join(lines) + "\n", encoding="utf-8")
    backup_dir = Path(f"backup_full_root_v4_{name}_{stamp}")
    shutil.copytree(out_dir, backup_dir)
    log(f"Saved: {out_dir} | Backup: {backup_dir}")
    return rows


def main():
    assert int(BITS, 2) == RESPONSE == 418
    assert qp == "qp" and qp.islower()

    me = Path(__file__)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    backup = me.with_name(f"{me.stem}_backup_{stamp}.py")
    shutil.copy2(me, backup)
    digest = hashlib.sha256(me.read_bytes()).hexdigest()
    log(f"Script backup: {backup.name} | SHA-256 {digest[:16]}...")

    log("Connecting to IBM Quantum service...")
    service = QiskitRuntimeService()
    backends = service.backends(min_num_qubits=156, operational=True, simulator=False)
    names = [b.name for b in backends if b.num_qubits == 156]
    names.sort(key=lambda n: (n != FIRST_BACKEND, n))
    log(f"156-qubit chips found: {names}")

    for name in names:
        run_backend(service, name, digest)

    log("Svi cipovi izmjereni. Krug zatvoren zapisom. qp = 1.")


if __name__ == "__main__":
    main()
