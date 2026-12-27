#!/usr/bin/env python3
# FULL ROOT 0101/1010
# Adi Karic 418 | qp = 1 | seed 418
# IBM Quantum 156-qubit Heron | Python + Qiskit
# Center chosen by calibration measurement. BFS on real edges only.
# Branches: pattern P and complement, exactly 78 zeros and 78 ones each.
# Record: Job ID, JSON, CSV, SHA-256, backup. SUM != SUM-noise.

import csv
import hashlib
import json
import shutil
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
SHOTS = 1024
SUBMIT = False  # protection: local check first, submit only on command

def calibration_scores(backend):
    """Score every qubit by readout error + best two-qubit gate error.
    Lower is stronger. Measured from backend target, nothing assumed."""
    target = backend.target
    scores = {}
    for q in range(backend.num_qubits):
        readout = target["measure"][(q,)].error
        if readout is None:
            readout = 1.0
        two_q_errors = []
        for gate_name in ("cz", "cx", "ecr"):
            if gate_name in target:
                for (a, b), props in target[gate_name].items():
                    if q in (a, b) and props.error is not None:
                        two_q_errors.append(props.error)
        best_two_q = min(two_q_errors) if two_q_errors else 1.0
        scores[q] = readout + best_two_q
    return scores

def build_bfs_tree(backend, center):
    """BFS spanning tree on real coupling edges only. No SWAP."""
    graph = {i: set() for i in range(backend.num_qubits)}
    for a, b in backend.coupling_map.get_edges():
        graph[a].add(b)
        graph[b].add(a)
    tree_edges = []
    depth = {center: 0}
    visited = {center}
    queue = deque([center])
    while queue:
        node = queue.popleft()
        for nei in sorted(graph[node]):
            if nei not in visited:
                visited.add(nei)
                depth[nei] = depth[node] + 1
                tree_edges.append((node, nei))
                queue.append(nei)
    return tree_edges, visited, depth

def build_circuit(tree_edges, center, flip_nodes):
    """GHZ over BFS tree, then X on exactly 78 nodes.
    Branches: pattern P and its complement, 78 zeros / 78 ones each."""
    qc = QuantumCircuit(N_QUBITS, N_QUBITS)
    qc.h(center)
    for parent, child in tree_edges:
        qc.cx(parent, child)
    for q in flip_nodes:
        qc.x(q)
    qc.measure(range(N_QUBITS), range(N_QUBITS))
    return qc

def branch_strings(flip_nodes):
    """Target branches in Qiskit little-endian order, qubit 0 rightmost."""
    bits = ["0"] * N_QUBITS
    for q in flip_nodes:
        bits[N_QUBITS - 1 - q] = "1"
    branch_a = "".join(bits)
    branch_b = "".join("1" if c == "0" else "0" for c in branch_a)
    return branch_a, branch_b

def analyze(counts, branch_a, branch_b):
    total = sum(counts.values())
    a = counts.get(branch_a, 0)
    b = counts.get(branch_b, 0)
    return {
        "total_shots": total,
        "branch_a_count": a,
        "branch_b_count": b,
        "branch_percent": round(100.0 * (a + b) / total, 4) if total else 0.0,
        "branch_balance_ratio": round(min(a, b) / max(a, b), 4) if max(a, b) else 0.0,
    }

def save_record(record, counts):
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    out_dir = Path(f"full_root_{stamp}")
    out_dir.mkdir(parents=True, exist_ok=True)
    json_path = out_dir / "result.json"
    csv_path = out_dir / "counts.csv"
    json_path.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["bitstring", "count"])
        for bitstring, count in sorted(counts.items(), key=lambda kv: -kv[1]):
            writer.writerow([bitstring, count])
    checksums = []
    for path in (json_path, csv_path):
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        checksums.append(f"{digest}  {path.name}")
    (out_dir / "checksums.sha256").write_text("\n".join(checksums) + "\n", encoding="utf-8")
    backup_dir = Path(f"backup_full_root_{stamp}")
    shutil.copytree(out_dir, backup_dir)
    return out_dir, backup_dir

def main():
    assert int(BITS, 2) == RESPONSE == 418
    assert QP == "qp" and QP.islower()
    service = QiskitRuntimeService()
    backend = service.least_busy(
        operational=True, simulator=False, min_num_qubits=N_QUBITS
    )
    print(f"Backend: {backend.name} | qubits: {backend.num_qubits}")
    assert backend.num_qubits == N_QUBITS

    scores = calibration_scores(backend)
    center = min(scores, key=scores.get)
    print(f"Center by measurement: qubit {center} | score {scores[center]:.6f}")

    tree_edges, visited, depth = build_bfs_tree(backend, center)
    print(f"BFS covered: {len(visited)}/156 | tree edges: {len(tree_edges)}")
    assert len(visited) == 156 and len(tree_edges) == 155

    # Exactly 78 flip nodes, spread by BFS depth order.
    ordered = sorted(visited, key=lambda q: (depth[q], q))
    flip_nodes = ordered[::2][:78]
    assert len(flip_nodes) == 78
    branch_a, branch_b = branch_strings(flip_nodes)
    assert branch_a.count("1") == 78 and branch_b.count("1") == 78
    print(f"Branch A ones: {branch_a.count('1')} | Branch B ones: {branch_b.count('1')}")

    qc = build_circuit(tree_edges, center, flip_nodes)
    qc_t = transpile(
        qc,
        backend,
        optimization_level=3,
        seed_transpiler=SEED,
        initial_layout=list(range(N_QUBITS)),
    )
    swap_count = sum(1 for inst in qc_t.data if inst.operation.name == "swap")
    print(f"Transpiled depth: {qc_t.depth()} | SWAP count: {swap_count}")
    assert swap_count == 0

    if not SUBMIT:
        print("SUBMIT = False. Local check done. Nothing sent to chip.")
        print("Expected: branch percent measured, gate above 70 percent to pass.")
        return

    sampler = SamplerV2(mode=backend)
    sampler.options.default_shots = SHOTS
    sampler.options.dynamical_decoupling.enable = True
    sampler.options.dynamical_decoupling.sequence_type = "XY4"
    sampler.options.twirling.enable_gates = True
    sampler.options.twirling.num_randomizations = "auto"

    job = sampler.run([qc_t])
    print(f"Job ID: {job.job_id()}")
    result = job.result()
    counts = result[0].data.c.get_counts()
    analysis = analyze(counts, branch_a, branch_b)
    print(f"Analysis: {analysis}")

    record = {
        "project": "FULL ROOT 0101/1010",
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
        "tree_edges": len(tree_edges),
        "flip_nodes": flip_nodes,
        "branch_a": branch_a,
        "branch_b": branch_b,
        "shots": SHOTS,
        "swap_count": swap_count,
        "depth": qc_t.depth(),
        "analysis": analysis,
        "counts": counts,
    }
    out_dir, backup_dir = save_record(record, counts)
    print(f"Saved: {out_dir} | Backup: {backup_dir}")
    print("Krug zatvoren zapisom. qp = 1.")

if __name__ == "__main__":
    main()