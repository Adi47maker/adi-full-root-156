import hashlib
import heapq
import json
import sys
from collections import Counter
from datetime import datetime, timezone

# FULL ROOT 0101/1010 - BFS PENALTY - slabi kubiti samo listovi
# Nalaz iz lokalne analize postojećih mjerenja 2026-12-26, kvota 0
qp = 1
SEED = 418
BITOVI = "110100010"
BACKEND_NAME = "ibm_fez"
NODES = 144
PENS = [0.025]
REPEATS = 1
SHOTS = 20000

# Izmjereno iz counts: greška % na 112/128/144/156
WEAK_PENALTY = {
    72: 10.0,    # 50% na 156, mrtav
    149: 10.0,   # 50% na 156, mrtav
    148: 8.0,    # 48% na 156
    13: 5.0,     # 35-38% svuda
    33: 5.0,
    14: 4.0,
    15: 4.0,
    19: 4.0,
    35: 3.0,
    34: 3.0,
    # iz analize grana: roditelji grana koje pucaju najvise
    39: 6.0,   # grana (39,33) puca 29-32% na svakoj velicini
    31: 4.0,   # grana (31,32) puca 18-22%
    89: 4.0,   # grana (89,90) puca 17-29%
    90: 3.0,   # grana (90,91) puca 16-24%
    47: 4.0,   # grane (47,46) i (47,57) pucaju 15-27%
    52: 3.0,   # grana (52,53) puca 14-23%
    150: 6.0,  # grana (150,149) puca 48-54% na 156
    147: 4.0,  # grana (147,148) puca 40-41% na 156
    71: 4.0,   # grana (71,72) puca 50% na 156
}
# Kazna za tacnu granu, iz izmjerenog pucanja veze
EDGE_PENALTY = {
    (39, 33): 10.0,
    (71, 72): 10.0,
    (150, 149): 10.0,
    (147, 148): 8.0,
    (31, 32): 6.0,
    (89, 90): 6.0,
    (47, 46): 6.0,
    (47, 57): 5.0,
    (90, 91): 5.0,
    (52, 53): 5.0,
    (33, 34): 4.0,
}
# Najbolji oko centra, greška 6-11%: 50, 58, 70, 71, 78, 88


def local_check():
    print("LOCAL CHECK - bez IBM, bez kvote")
    print(f"NODES {NODES} | PENS {PENS} | REPEATS {REPEATS} | SHOTS {SHOTS}")
    print("Kazne za slabe kubite:")
    for q, p in sorted(WEAK_PENALTY.items(), key=lambda x: -x[1]):
        print(f"  qubit {q}: penalty {p}")
    print("Kazne za grane koje pucaju:")
    for e, p in sorted(EDGE_PENALTY.items(), key=lambda x: -x[1]):
        print(f"  grana {e}: penalty {p}")
    assert qp == 1
    assert NODES % 2 == 0, "VAGA: broj kubita mora biti paran"
    print(f"VAGA: {NODES//2} = {NODES//2}")
    print("Pravilo: slab kubit ulazi zadnji i ne vodi granu dalje")
    print("qp = 1")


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
        if q in WEAK_PENALTY:
            continue
        gate = [e for (u, v), e in edge_err.items() if u == q]
        scores[q] = readout[q] + (sum(gate) / len(gate) if gate else 0.01)
    center = min(scores, key=scores.get)
    return center, scores


def bfs_penalty(backend, center, readout, edge_err, nodes):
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
        # kazna djeteta: slab kubit ulazi kasno, kao list
        child_penalty = WEAK_PENALTY.get(child, 0.0)
        # kazna roditelja: kroz slab kubit se ne prolazi dalje
        parent_penalty = WEAK_PENALTY.get(parent, 0.0) * 2.0
        cost = err + readout[child] + child_penalty + parent_penalty
        heapq.heappush(heap, (dead, depth[parent] + 1 + parent_penalty,
                              cost, parent, child))

    for nxt in neighbors[center]:
        push(center, nxt)
    while heap and len(visited) < nodes:
        dead, d, cost, parent, child = heapq.heappop(heap)
        if child in seen:
            continue
        seen.add(child)
        visited.append(child)
        edges.append((parent, child))
        depth[child] = depth[parent] + 1
        for nxt in neighbors[child]:
            if nxt not in seen:
                push(child, nxt)
    return visited, edges, depth


def build_circuit(backend, center, visited, edges, pen):
    from qiskit import QuantumCircuit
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
    nule = len(visited) - jedinice
    assert nule == jedinice == len(visited) // 2, f"VAGA GREŠKA 0={nule} 1={jedinice}"
    for q in visited:
        qc.rx(pen, q)
    qc.barrier()
    for i, q in enumerate(visited):
        qc.measure(q, i)
    return qc


def metrics(counts, visited, edges):
    nodes = len(visited)
    a = "".join("1" if i % 2 == 1 else "0" for i in range(nodes))[::-1]
    b = "".join("0" if c == "1" else "1" for c in a)
    total = sum(counts.values())
    pop = (counts.get(a, 0) + counts.get(b, 0)) / total if total else 0.0
    parity = sum(c if s.count("1") % 2 == 0 else -c for s, c in counts.items()) / total
    f_est = (pop * max(parity, 0.0)) ** 0.5
    hamming = Counter()
    qubit_err = [0] * nodes
    index = {q: i for i, q in enumerate(visited)}
    edge_same = edge_total = 0
    for state, count in counts.items():
        da = sum(1 for x, y in zip(state, a) if x != y)
        target = a if da <= nodes - da else b
        hamming[min(da, nodes - da)] += count
        for i in range(nodes):
            if state[nodes - 1 - i] != target[nodes - 1 - i]:
                qubit_err[i] += count
        for parent, child in edges:
            tp = target[nodes - 1 - index[parent]]
            tc = target[nodes - 1 - index[child]]
            sp = state[nodes - 1 - index[parent]]
            sc = state[nodes - 1 - index[child]]
            if (sp == sc) == (tp == tc):
                edge_same += count
            edge_total += count
    mean_h = sum(d * c for d, c in hamming.items()) / total
    near = {d: round(100.0 * hamming.get(d, 0) / total, 4) for d in range(0, 11)}
    worst = sorted([(visited[i], round(100.0 * qubit_err[i] / total, 2))
                    for i in range(nodes)], key=lambda x: -x[1])[:10]
    edge_corr = round(100.0 * edge_same / edge_total, 2) if edge_total else 0.0
    return pop * 100.0, parity, f_est, mean_h, near, worst, edge_corr


def main():
    if "--local" in sys.argv:
        local_check()
        return
    from qiskit import transpile
    from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler

    service = QiskitRuntimeService()
    backend = service.backend(BACKEND_NAME)
    print(f"Backend: {backend.name} | qubits: {backend.num_qubits} | pending: {backend.status().pending_jobs}")
    readout, edge_err = errors(backend)
    center, scores = measured_center(backend, readout, edge_err)
    print(f"Center by measurement: qubit {center} | score {scores[center]:.6f}")
    visited, edges, depth = bfs_penalty(backend, center, readout, edge_err, NODES)
    assert len(visited) == NODES and len(set(visited)) == NODES, "ČVOROVI/DUPLE GREŠKA"
    assert len(edges) == NODES - 1, "NIT NIJE POVEZANA"
    dead_in_tree = [e for e in edges if edge_err.get(e, 0.01) >= 0.05]
    parents = {p for p, c in edges}
    weak_as_parent = sorted([q for q in WEAK_PENALTY if q in parents])
    weak_in_tree = sorted([q for q in WEAK_PENALTY if q in visited])
    print("DUPLE: 0")
    print(f"PRAZAN PROSTOR: 0 od {NODES}")
    print(f"PANINI NIT: povezana, dubina {max(depth.values())}")
    print(f"VAGA: {NODES//2} = {NODES//2}")
    print(f"MRTVE GRANE U STABLU: {len(dead_in_tree)} {dead_in_tree}")
    print(f"SLABI KUBITI U STABLU: {weak_in_tree}")
    print(f"SLABI KAO RODITELJ, prolaz: {weak_as_parent}")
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

    job_args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if job_args:
        job = service.job(job_args[0])
        print(f"Job ID (nastavak): {job.job_id()}")
    else:
        job = sampler.run(circuits)
        print(f"Job ID: {job.job_id()}")
    result = job.result()

    rows = []
    print("=== FULL ROOT BFS PENALTY ===")
    for (pen, rep, swaps, depth_c), pub in zip(labels, result):
        counts = pub.data.c.get_counts()
        pop, parity, f_est, mean_h, near, worst, edge_corr = metrics(counts, visited, edges)
        rows.append({"pen": pen, "rep": rep, "swap": swaps, "depth": depth_c,
                     "population_percent": pop, "parity": parity, "F_est": f_est,
                     "mean_hamming": mean_h, "near_percent": near,
                     "worst_qubits_measured": worst,
                     "edge_correlation_percent": edge_corr, "counts": counts})
        print(f"pen{pen:.3f} r{rep}: population {pop:.4f}% | parity {parity:.6f} | "
              f"F {f_est:.6f} | mean Hamming {mean_h:.2f} | edge corr {edge_corr}% | SWAP {swaps}")
        print(f"  blizu cilja %: {near}")
        print(f"  najgori kubiti izmjereni: {worst}")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    report = {"project": "FULL ROOT 0101/1010 BFS PENALTY", "nodes_count": NODES,
              "qp": qp, "bitovi": BITOVI, "backend": backend.name,
              "job_id": job.job_id(), "center": center, "nodes": visited,
              "edges": edges, "weak_penalty": WEAK_PENALTY, "shots": SHOTS,
              "rows": rows, "timestamp_utc": stamp}
    path = f"full_root_bfs_penalty_{NODES}_{stamp}.json"
    backup = f"full_root_bfs_penalty_{NODES}_{stamp}_backup.json"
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
