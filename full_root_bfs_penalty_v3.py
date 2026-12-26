import hashlib
import heapq
import json
import sys
from collections import Counter
from datetime import datetime, timezone

# FULL ROOT 0101/1010 - BFS PENALTY V3 - VAGA CENTAR 0
# cijena = 0 + (dubina - 9) x 2.2 + kazne x 0.5 + granica 18 + kalibracija %
qp = 1
SEED = 418
BITOVI = "110100010"
BACKEND_NAME = "ibm_fez"
NODES = 144
PENS = [0.025]
REPEATS = 1
SHOTS = 20000
DEPTH_WEIGHT = 2.2
MAX_DEPTH = 18
DEPTH_CAP_PENALTY = 20.0
PENALTY_SCALE = 0.5
VAGA_CENTER = 0.0

WEAK_PENALTY = {
    72: 10.0, 149: 10.0, 148: 8.0, 13: 5.0, 33: 5.0,
    14: 4.0, 15: 4.0, 19: 4.0, 35: 3.0, 34: 3.0,
    39: 6.0, 31: 4.0, 89: 4.0, 90: 3.0, 47: 4.0,
    52: 3.0, 150: 6.0, 147: 4.0, 71: 4.0,
}
EDGE_PENALTY = {
    (39, 33): 10.0, (71, 72): 10.0, (150, 149): 10.0,
    (147, 148): 8.0, (31, 32): 6.0, (89, 90): 6.0,
    (47, 46): 6.0, (47, 57): 5.0, (90, 91): 5.0,
    (52, 53): 5.0, (33, 34): 4.0,
}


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
    assert NODES % 2 == 0
    print(f"VAGA: {NODES//2} = {NODES//2}")
    print(f"VAGA CENTAR {VAGA_CENTER}: cijena = (dubina - {MAX_DEPTH/2}) x {DEPTH_WEIGHT} "
          f"+ kazne x {PENALTY_SCALE} + granica dubine {MAX_DEPTH} "
          "+ greska kalibracije u %")
    print("Negativno = blizu centra i cisto | 0 = balans | pozitivno = duboko i slabo")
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
    print(f"GRESKA GRANA: stvarno procitano {real}, fallback {fallback}")
    return readout, edge_err


def measured_center(backend, readout, edge_err):
    scores = {}
    for q in range(backend.num_qubits):
        if q in WEAK_PENALTY:
            continue
        gate = [e for (u, v), e in edge_err.items() if u == q]
        scores[q] = readout[q] + (sum(gate) / len(gate) if gate else 0.01)
    return min(scores, key=scores.get), scores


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
        dead_penalty = 50.0 if err >= 0.05 else 0.0
        child_penalty = WEAK_PENALTY.get(child, 0.0) * PENALTY_SCALE
        parent_penalty = WEAK_PENALTY.get(parent, 0.0) * PENALTY_SCALE
        child_depth = depth[parent] + 1
        cap_penalty = max(0, child_depth - MAX_DEPTH) * DEPTH_CAP_PENALTY
        # VAGA CENTAR 0: lijevo dubina, desno kazne, balans oko 0
        cost = (VAGA_CENTER
                + (child_depth - MAX_DEPTH / 2) * DEPTH_WEIGHT
                + cap_penalty
                + child_penalty + parent_penalty
                + EDGE_PENALTY.get((parent, child), 0.0) * PENALTY_SCALE
                + dead_penalty
                + (err + readout[child]) * 100.0)
        heapq.heappush(heap, (cost, parent, child))

    for nxt in neighbors[center]:
        push(center, nxt)
    while heap and len(visited) < nodes:
        cost, parent, child = heapq.heappop(heap)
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
    assert nule == jedinice == len(visited) // 2
    for q in visited:
        qc.rx(pen, q)
    qc.barrier()
    for i, q in enumerate(visited):
        qc.measure(q, i)
    return qc


def metrics(counts, visited):
    nodes = len(visited)
    a = "".join("1" if i % 2 == 1 else "0" for i in range(nodes))[::-1]
    b = "".join("0" if c == "1" else "1" for c in a)
    total = sum(counts.values())
    pop = (counts.get(a, 0) + counts.get(b, 0)) / total if total else 0.0
    parity = sum(c if s.count("1") % 2 == 0 else -c
                 for s, c in counts.items()) / total
    f_est = (pop * max(parity, 0.0)) ** 0.5
    hamming = Counter()
    for state, count in counts.items():
        da = sum(1 for x, y in zip(state, a) if x != y)
        hamming[min(da, nodes - da)] += count
    mean_h = sum(k * v for k, v in hamming.items()) / total
    return {"population": pop, "parity": parity, "f_est": f_est,
            "hamming_mean": mean_h, "target_a": a, "target_b": b}


def main():
    if "--local" in sys.argv:
        local_check()
        return
    local_check()
    from qiskit import generate_preset_pass_manager
    from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
    service = QiskitRuntimeService()
    backend = service.backend(BACKEND_NAME)
    readout, edge_err = errors(backend)
    center, _ = measured_center(backend, readout, edge_err)
    visited, edges, depth = bfs_penalty(backend, center, readout,
                                        edge_err, NODES)
    print(f"CENTAR {center} | kubita {len(visited)} | "
          f"max dubina {max(depth.values())}")
    print(f"VAGA CENTAR {VAGA_CENTER} aktivna: DEPTH_WEIGHT {DEPTH_WEIGHT} "
          f"MAX_DEPTH {MAX_DEPTH} PENALTY_SCALE {PENALTY_SCALE}")
    circuits = []
    meta = []
    for pen in PENS:
        for rep in range(REPEATS):
            circuits.append(build_circuit(backend, center, visited,
                                          edges, pen))
            meta.append((pen, rep))
    pm = generate_preset_pass_manager(optimization_level=3, backend=backend)
    isa = [pm.run(c) for c in circuits]
    options = {
        "dynamical_decoupling": {"enable": True, "sequence_type": "XY4"},
        "twirling": {"enable_gates": True},
    }
    sampler = SamplerV2(mode=backend, options=options)
    job = sampler.run(isa, shots=SHOTS)
    print(f"JOB {job.job_id()}")
    result = job.result()
    rows = []
    for (pen, rep), pub in zip(meta, result):
        counts = pub.data.c.get_counts()
        m = metrics(counts, visited)
        print(f"pen{pen} r{rep}: pop {100*m['population']:.4f}% | "
              f"hamming {m['hamming_mean']:.2f} | f_est {m['f_est']:.4f}")
        rows.append({"pen": pen, "rep": rep, "counts": counts,
                     "metrics": m})
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    report = {"job_id": job.job_id(), "backend": BACKEND_NAME,
              "nodes": visited, "edges": edges, "center": center,
              "depth": {str(k): v for k, v in depth.items()},
              "depth_weight": DEPTH_WEIGHT, "max_depth": MAX_DEPTH,
              "penalty_scale": PENALTY_SCALE, "vaga_center": VAGA_CENTER,
              "weak_penalty": {str(k): v for k, v in WEAK_PENALTY.items()},
              "edge_penalty": {str(k): v for k, v in EDGE_PENALTY.items()},
              "shots": SHOTS, "rows": rows, "qp": qp, "bitovi": BITOVI}
    text = json.dumps(report, ensure_ascii=False)
    report["sha256"] = hashlib.sha256(text.encode()).hexdigest()
    name = f"full_root_{NODES}_fez_bfs_penalty_v3_{stamp}.json"
    with open(name, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False)
    print(f"SACUVANO {name}")
    print(f"SHA256 {report['sha256']}")
    print("qp = 1")


if __name__ == "__main__":
    main()
