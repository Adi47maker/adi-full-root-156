import hashlib
import heapq
import json
import sys
from collections import Counter
from datetime import datetime, timezone

from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler

# SUPER FULL ROOT 0101/1010 - 156 - ibm_fez BFS v3 - zaobilazi mrtve grane
qp = 1
SEED = 418
BITOVI = "110100010"
BACKEND_NAME = "ibm_fez"
NODES = 156
PENS = [0.015, 0.020, 0.025]
REPEATS = 2
SHOTS = 20000


def errors(backend):
    props = backend.properties()
    readout = {}
    for q in range(backend.num_qubits):
        try:
            readout[q] = float(props.readout_error(q) or 0.0)
        except Exception:
            readout[q] = 0.01
    edge_err = {}
    real = fallback = 0
    for u, v in backend.coupling_map.get_edges():
        err = None
        for gate in ("cz", "cx", "ecr"):
            try:
                val = props.gate_error(gate, [u, v])
                if val is not None:
                    err = float(val)
                    break
            except Exception:
                pass
        if err is None:
            err = 0.01
            fallback += 1
        else:
            real += 1
        edge_err[(u, v)] = err
    print(f"GREŠKA GRANA: stvarno pročitano {real}, fallback {fallback}")
    return readout, edge_err


def measured_center(backend, readout, edge_err):
    scores = {}
    for q in range(backend.num_qubits):
        gate = [e for (u, v), e in edge_err.items() if u == q]
        scores[q] = readout[q] + (sum(gate) / len(gate) if gate else 0.01)
    center = min(scores, key=scores.get)
    return center, scores


def bfs_avoid_dead(backend, center, readout, edge_err, nodes):
    neighbors = {q: set() for q in range(backend.num_qubits)}
    for u, v in backend.coupling_map.get_edges():
        neighbors[u].add(v)
    visited = [center]
    seen = {center}
    edges = []
    depth = {center: 0}
    heap = []

    def push(parent, child):
        err = edge_err.get((parent, child), 0.01)
        dead = 1 if err >= 0.05 else 0
        # prvo izbjegni mrtvu granu, pa plitko, pa mala greska, pa slab readout djeteta
        heapq.heappush(heap, (dead, depth[parent] + 1, err + readout[child], parent, child))

    for nxt in neighbors[center]:
        push(center, nxt)
    while heap and len(visited) < nodes:
        dead, d, cost, parent, child = heapq.heappop(heap)
        if child in seen:
            continue
        seen.add(child)
        visited.append(child)
        edges.append((parent, child))
        depth[child] = d
        for nxt in neighbors[child]:
            if nxt not in seen:
                push(child, nxt)
    return visited, edges, depth


def build_circuit(backend, center, visited, edges, pen):
    qc = QuantumCircuit(backend.num_qubits, len(visited))
    qc.h(center)
    for parent, child in edges:
        qc.cx(parent, child)
    qc.barrier()
    jedinice = 0
    for i, q in enumerate(visited):
        if i % 2 == 1:
            qc.x(q)
            jedinice += 1
    assert len(visited) - jedinice == 78 and jedinice == 78, "VAGA GREŠKA"
    for q in visited:
        qc.rx(pen, q)
    qc.barrier()
    for i, q in enumerate(visited):
        qc.measure(q, i)
    return qc


def metrics(counts, nodes):
    a = "".join("1" if i % 2 == 1 else "0" for i in range(nodes))[::-1]
    b = "".join("0" if c == "1" else "1" for c in a)
    total = sum(counts.values())
    pop = (counts.get(a, 0) + counts.get(b, 0)) / total if total else 0.0
    parity = sum(c if s.count("1") % 2 == 0 else -c for s, c in counts.items()) / total
    f_est = (pop * max(parity, 0.0)) ** 0.5
    hamming = Counter()
    for state, count in counts.items():
        da = sum(1 for x, y in zip(state, a) if x != y)
        db = sum(1 for x, y in zip(state, b) if x != y)
        hamming[min(da, db)] += count
    mean_h = sum(d * c for d, c in hamming.items()) / total
    near = {d: round(100.0 * hamming.get(d, 0) / total, 4) for d in range(0, 11)}
    return pop * 100.0, parity, f_est, mean_h, near


def main():
    service = QiskitRuntimeService()
    backend = service.backend(BACKEND_NAME)
    print(f"Backend: {backend.name} | qubits: {backend.num_qubits} | pending: {backend.status().pending_jobs}")
    readout, edge_err = errors(backend)
    center, scores = measured_center(backend, readout, edge_err)
    print(f"Center by measurement: qubit {center} | score {scores[center]:.6f}")
    visited, edges, depth = bfs_avoid_dead(backend, center, readout, edge_err, NODES)
    assert len(visited) == 156 and len(set(visited)) == 156, "ČVOROVI/DUPLE GREŠKA"
    assert len(edges) == 155, "NIT NIJE POVEZANA"
    assert set(visited) == set(range(156)), "PRAZAN PROSTOR"
    dead_in_tree = [e for e in edges if edge_err.get(e, 0.01) >= 0.05]
    print("DUPLE: 0")
    print("PRAZAN PROSTOR: 0 od 156")
    print(f"PANINI NIT: povezana, dubina {max(depth.values())}")
    print("VAGA: 78 = 78")
    print(f"MRTVE GRANE U STABLU: {len(dead_in_tree)} {dead_in_tree}")
    weakest_q = sorted(visited, key=lambda q: -readout[q])[:10]
    print("NAJSLABIJI KUBITI:", [(q, round(readout[q], 5)) for q in weakest_q])
    print(f"pens: {PENS} | repeats: {REPEATS} | shots: {SHOTS}")

    circuits, labels = [], []
    for rep in range(1, REPEATS + 1):
        for pen in PENS:
            qc = build_circuit(backend, center, visited, edges, pen)
            t_qc = transpile(qc, backend=backend, initial_layout=list(range(156)),
                             optimization_level=3, seed_transpiler=SEED)
            circuits.append(t_qc)
            labels.append((pen, rep, t_qc.count_ops().get("swap", 0), t_qc.depth()))
    print("SWAP po kolu:", [x[2] for x in labels])
    print("Dubina kola:", [x[3] for x in labels])

    sampler = Sampler(mode=backend)
    sampler.options.default_shots = SHOTS
    try:
        sampler.options.dynamical_decoupling.enable = True
        sampler.options.dynamical_decoupling.sequence_type = "XY4"
        sampler.options.twirling.enable_gates = True
        sampler.options.twirling.enable_measure = True
        print("TUNEL: DD XY4 + twirling uključeni")
    except Exception as exc:
        print(f"DD/twirling options not set: {exc}")

    if len(sys.argv) > 1:
        job = service.job(sys.argv[1])
        print(f"Job ID (nastavak): {job.job_id()}")
    else:
        job = sampler.run(circuits)
        print(f"Job ID: {job.job_id()}")
    result = job.result()

    rows = []
    print("=== SUPER FULL ROOT 156 FEZ BFS v3 ===")
    for (pen, rep, swaps, depth_c), pub in zip(labels, result):
        counts = pub.data.c.get_counts()
        pop, parity, f_est, mean_h, near = metrics(counts, len(visited))
        rows.append({"pen": pen, "rep": rep, "swap": swaps, "depth": depth_c,
                     "population_percent": pop, "parity": parity, "F_est": f_est,
                     "mean_hamming": mean_h, "near_percent": near,
                     "counts": counts})
        print(f"pen{pen:.3f} r{rep}: population {pop:.4f}% | parity {parity:.6f} | F {f_est:.6f} | mean Hamming {mean_h:.2f} | SWAP {swaps}")
        print(f"  blizu cilja %: {near}")
    for pen in PENS:
        vals = [r["population_percent"] for r in rows if r["pen"] == pen]
        hs = [r["mean_hamming"] for r in rows if r["pen"] == pen]
        print(f"pen{pen:.3f}: mean pop {sum(vals)/len(vals):.4f}% | mean Hamming {sum(hs)/len(hs):.2f}")
    best = min(PENS, key=lambda p: sum(r["mean_hamming"] for r in rows if r["pen"] == p) / REPEATS)
    print(f"BEST pen{best:.3f} po Hamming udaljenosti")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    report = {"project": "SUPER FULL ROOT 0101/1010", "version": "v3", "qp": qp,
              "bitovi": BITOVI, "backend": backend.name, "job_id": job.job_id(),
              "center": center, "nodes": visited, "edges": edges, "shots": SHOTS,
              "rows": rows, "timestamp_utc": stamp}
    path = f"super_full_root_156_fez_bfs_v3_{stamp}.json"
    backup = f"super_full_root_156_fez_bfs_v3_{stamp}_backup.json"
    for p in (path, backup):
        with open(p, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
    h1 = hashlib.sha256(open(path, "rb").read()).hexdigest()
    h2 = hashlib.sha256(open(backup, "rb").read()).hexdigest()
    assert h1 == h2, "STOP: hash se ne podudara"
    print(f"Saved: {path}")
    print(f"SHA-256: {h1}")
    print("qp = 1")


if __name__ == "__main__":
    main()
