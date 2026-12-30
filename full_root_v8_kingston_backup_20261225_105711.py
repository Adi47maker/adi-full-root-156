#!/usr/bin/env python3
# FULL ROOT 0101/1010 V8
# Adi Karic 418 | qp = 1 | seed 418
# IBM Quantum ibm_kingston | Python + Qiskit
# Repeatability: same circuits repeated 3x in ONE job, shots 2048.
# N=24,32,48 with pen0.002 (V5 BAL) and pen0.016 (V7 chosen).
# Mean and spread per config. Branches half/half. XY4 + twirling.

import csv
import hashlib
import json
import shutil
import statistics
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
BACKEND_NAME = "ibm_kingston"
N_LIST = [24, 32, 48]
PENALTIES = [0.002, 0.016]
REPEATS = 3
SHOTS = 2048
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
    }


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
    backend = service.backend(BACKEND_NAME)
    log(f"Backend: {backend.name} | qubits: {backend.num_qubits} | pending: {backend.status().pending_jobs}")

    readout, edge_error, scores = calibration(backend)
    center = min(scores, key=scores.get)
    log(f"Center by measurement: qubit {center} | score {scores[center]:.6f}")
    graph = graph_of(backend)

    circuits, meta = [], []
    for n in N_LIST:
        for pen in PENALTIES:
            nodes, parent = greedy_tree(graph, center, readout, edge_error, n, pen)
            qc, branch_a, branch_b = build_circuit(nodes, parent, center)
            qc_t = transpile(qc, backend, optimization_level=3, seed_transpiler=SEED,
                             initial_layout=nodes, routing_method="none")
            assert qc_t.count_ops().get("swap", 0) == 0
            for r in range(REPEATS):
                circuits.append(qc_t)
                meta.append({"name": f"N{n}_pen{pen}_r{r + 1}", "config": f"N{n}_pen{pen}",
                             "n": n, "penalty": pen, "repeat": r + 1, "nodes": nodes,
                             "branch_a": branch_a, "branch_b": branch_b, "depth": qc_t.depth()})
            log(f"N={n} pen{pen}: depth {qc_t.depth()} | repeats {REPEATS} | SWAP 0")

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
        log(f"RESULT {m['name']} | depth {m['depth']} | measured {a['branch_percent']:.4f}% | A {a['branch_a_count']} B {a['branch_b_count']}")

    log("SUMMARY mean +- spread:")
    summary = {}
    for config in sorted({r["config"] for r in rows}):
        vals = [r["branch_percent"] for r in rows if r["config"] == config]
        mean = statistics.mean(vals)
        spread = statistics.pstdev(vals) if len(vals) > 1 else 0.0
        summary[config] = {"values": vals, "mean": round(mean, 4), "spread": round(spread, 4)}
        log(f"  {config}: {vals} | mean {mean:.4f}% | spread {spread:.4f}")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    out_dir = Path(f"full_root_v8_kingston_{stamp}")
    out_dir.mkdir(parents=True, exist_ok=True)
    record = {
        "project": "FULL ROOT 0101/1010 V8",
        "author": "Adi Karic 418",
        "qp": qp, "seed": SEED, "root": ROOT, "bits": BITS,
        "backend": backend.name, "job_id": job.job_id(),
        "center": center, "center_score": scores[center],
        "shots": SHOTS, "script_sha256": digest,
        "summary": summary, "rows": rows,
    }
    json_path = out_dir / "result.json"
    csv_path = out_dir / "curve.csv"
    json_path.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "n", "penalty", "repeat", "depth", "branch_percent"])
        for r in rows:
            writer.writerow([r["name"], r["n"], r["penalty"], r["repeat"], r["depth"], r["branch_percent"]])
    lines = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}" for p in (json_path, csv_path)]
    (out_dir / "checksums.sha256").write_text("\n".join(lines) + "\n", encoding="utf-8")
    backup_dir = Path(f"backup_full_root_v8_kingston_{stamp}")
    shutil.copytree(out_dir, backup_dir)
    log(f"Saved: {out_dir} | Backup: {backup_dir}")
    log("Krug zatvoren zapisom. qp = 1.")


if __name__ == "__main__":
    main()
