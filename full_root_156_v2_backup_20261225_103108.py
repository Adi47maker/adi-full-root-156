#!/usr/bin/env python3
# FULL ROOT 0101/1010 V2
# Adi Karic 418 | qp = 1 | seed 418
# IBM Quantum 156-qubit ibm_fez | Python + Qiskit
# Lessons applied:
# - backend direct, no least_busy search, no instance hunt
# - CX edges in parallel layers, no shared qubit in a layer, depth cut
# - every step printed with time and flush, never blind loading
# - branch survival predicted from calibration before submit
# - script backup + SHA-256 before submit, original untouched
# Center by calibration. BFS real edges only. Branches 78 / 78.
# XY4 dynamical decoupling + gate twirling. Job ID, JSON, CSV, SHA-256.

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
N_QUBITS = 156
BACKEND_NAME = "ibm_fez"
SHOTS = 1024
SUBMIT = True  # command given: try on 156 qubits now

T0 = time.time()


def log(msg):
    print(f"[{time.time() - T0:7.1f}s] {msg}", flush=True)


def calibration(backend):
    """Readout error per qubit, two-qubit error per edge. Measured."""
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
        best = min(
            (e for (a, b), e in edge_error.items() if q in (a, b)),
            default=1.0,
        )
        scores[q] = readout[q] + best
    return readout, edge_error, scores


def bfs_tree(backend, center):
    graph = {i: set() for i in range(backend.num_qubits)}
    for a, b in backend.coupling_map.get_edges():
        graph[a].add(b)
        graph[b].add(a)
    edges, depth, visited = [], {center: 0}, {center}
    queue = deque([center])
    while queue:
        node = queue.popleft()
        for nei in sorted(graph[node]):
            if nei not in visited:
                visited.add(nei)
                depth[nei] = depth[node] + 1
                edges.append((node, nei))
                queue.append(nei)
    return edges, visited, depth


def parallel_layers(edges, depth):
    """Greedy edge coloring: layers where no qubit repeats.
    Parent before child respected by sorting on depth first."""
    ordered = sorted(edges, key=lambda e: (depth[e[0]], e[0], e[1]))
    layers, used = [], []
    placed_depth = {}
    for parent, child in ordered:
        start = placed_depth.get(parent, -1) + 1
        i = start
        while True:
            while i >= len(layers):
                layers.append([])
                used.append(set())
            if parent not in used[i] and child not in used[i]:
                layers[i].append((parent, child))
                used[i].add(parent)
                used[i].add(child)
                placed_depth[child] = i
                break
            i += 1
    return layers


def build_circuit(layers, center, flip_nodes):
    qc = QuantumCircuit(N_QUBITS, N_QUBITS)
    qc.h(center)
    for layer in layers:
        for parent, child in layer:
            qc.cx(parent, child)
        qc.barrier()
    for q in flip_nodes:
        qc.x(q)
    qc.measure(range(N_QUBITS), range(N_QUBITS))
    return qc


def branch_strings(flip_nodes):
    bits = ["0"] * N_QUBITS
    for q in flip_nodes:
        bits[N_QUBITS - 1 - q] = "1"
    a = "".join(bits)
    b = "".join("1" if c == "0" else "0" for c in a)
    return a, b


def predict(readout, edge_error, edges):
    """Rough survival: product of (1 - error) over edges and readouts."""
    log_p = sum(math.log1p(-min(edge_error.get((min(a, b), max(a, b)), 0.01), 0.99)) for a, b in edges)
    log_p += sum(math.log1p(-min(readout[q], 0.99)) for q in range(N_QUBITS))
    return math.exp(log_p)


def analyze(counts, branch_a, branch_b):
    total = sum(counts.values())
    a, b = counts.get(branch_a, 0), counts.get(branch_b, 0)
    top = sorted(counts.items(), key=lambda kv: -kv[1])[:10]
    return {
        "total_shots": total,
        "branch_a_count": a,
        "branch_b_count": b,
        "branch_percent": round(100.0 * (a + b) / total, 4) if total else 0.0,
        "branch_balance_ratio": round(min(a, b) / max(a, b), 4) if max(a, b) else 0.0,
        "unique_bitstrings": len(counts),
        "top10": top,
    }


def save_record(record, counts):
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    out_dir = Path(f"full_root_v2_{stamp}")
    out_dir.mkdir(parents=True, exist_ok=True)
    json_path = out_dir / "result.json"
    csv_path = out_dir / "counts.csv"
    json_path.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["bitstring", "count"])
        for bitstring, count in sorted(counts.items(), key=lambda kv: -kv[1]):
            writer.writerow([bitstring, count])
    lines = []
    for path in (json_path, csv_path):
        lines.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}")
    (out_dir / "checksums.sha256").write_text("\n".join(lines) + "\n", encoding="utf-8")
    backup_dir = Path(f"backup_full_root_v2_{stamp}")
    shutil.copytree(out_dir, backup_dir)
    return out_dir, backup_dir


def main():
    assert int(BITS, 2) == RESPONSE == 418
    assert QP == "qp" and QP.islower()

    # Backup this script first, original untouched.
    me = Path(__file__)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    backup = me.with_name(f"{me.stem}_backup_{stamp}.py")
    shutil.copy2(me, backup)
    digest = hashlib.sha256(me.read_bytes()).hexdigest()
    log(f"Script backup: {backup.name} | SHA-256 {digest[:16]}...")

    log("Connecting to IBM Quantum service...")
    service = QiskitRuntimeService()
    backend = service.backend(BACKEND_NAME)
    log(f"Backend: {backend.name} | qubits: {backend.num_qubits} | pending jobs: {backend.status().pending_jobs}")
    assert backend.num_qubits == N_QUBITS

    readout, edge_error, scores = calibration(backend)
    center = min(scores, key=scores.get)
    log(f"Center by measurement: qubit {center} | score {scores[center]:.6f}")

    edges, visited, depth = bfs_tree(backend, center)
    log(f"BFS covered: {len(visited)}/156 | tree edges: {len(edges)} | max depth: {max(depth.values())}")
    assert len(visited) == 156 and len(edges) == 155

    ordered = sorted(visited, key=lambda q: (depth[q], q))
    flip_nodes = ordered[::2][:78]
    assert len(flip_nodes) == 78
    branch_a, branch_b = branch_strings(flip_nodes)
    assert branch_a.count("1") == 78 and branch_b.count("1") == 78
    log("Branches: 78 ones / 78 ones, vaga tacna")

    layers = parallel_layers(edges, depth)
    log(f"Parallel CX layers: {len(layers)}")

    survival = predict(readout, edge_error, edges)
    log(f"Predicted branch survival from calibration: {100.0 * survival:.4f} percent")

    qc = build_circuit(layers, center, flip_nodes)
    log("Transpiling, optimization_level 3...")
    qc_t = transpile(
        qc,
        backend,
        optimization_level=3,
        seed_transpiler=SEED,
        initial_layout=list(range(N_QUBITS)),
        routing_method="none",
        scheduling_method="alap",
    )
    ops = qc_t.count_ops()
    swap_count = ops.get("swap", 0)
    log(f"Transpiled depth: {qc_t.depth()} | SWAP: {swap_count} | ops: {dict(ops)}")
    assert swap_count == 0

    if not SUBMIT:
        log("SUBMIT = False. Nothing sent.")
        return

    sampler = SamplerV2(mode=backend)
    sampler.options.default_shots = SHOTS
    sampler.options.dynamical_decoupling.enable = True
    sampler.options.dynamical_decoupling.sequence_type = "XY4"
    sampler.options.twirling.enable_gates = True
    sampler.options.twirling.num_randomizations = "auto"

    log(f"Submitting to {backend.name}, shots {SHOTS}...")
    job = sampler.run([qc_t])
    log(f"Job ID: {job.job_id()}")
    log("Waiting for result, queue time is not ours...")
    result = job.result()
    counts = result[0].data.c.get_counts()
    analysis = analyze(counts, branch_a, branch_b)
    log(f"Analysis: {analysis}")

    record = {
        "project": "FULL ROOT 0101/1010 V2",
        "author": "Adi Karic 418",
        "qp": QP,
        "seed": SEED,
        "root": ROOT,
        "bits": BITS,
        "backend": backend.name,
        "job_id": job.job_id(),
        "center": center,
        "center_score": scores[center],
        "covered_qubits": len(visited),
        "tree_edges": len(edges),
        "parallel_layers": len(layers),
        "flip_nodes": flip_nodes,
        "branch_a": branch_a,
        "branch_b": branch_b,
        "shots": SHOTS,
        "swap_count": swap_count,
        "depth": qc_t.depth(),
        "ops": dict(ops),
        "predicted_survival_percent": round(100.0 * survival, 4),
        "script_sha256": digest,
        "analysis": analysis,
        "counts": counts,
    }
    out_dir, backup_dir = save_record(record, counts)
    log(f"Saved: {out_dir} | Backup: {backup_dir}")
    log("Krug zatvoren zapisom. qp = 1.")


if __name__ == "__main__":
    main()
