import hashlib
import heapq
import json
import sys
from collections import Counter
from datetime import datetime, timezone

# FULL ROOT QVANTUM 0101/1010 - 156 SCALE V1
# Vaga: lijevo FEZ native stablo, desno BFS vaga stablo, centar 0
# Progresivni RX udar, centar iskljucen iz udara
# Autor: Adi Karić 418 | GitHub: Adi47maker
qp = 1
SEED = 418
BITOVI = "110100010"
ROOT = 10**12
BACKEND_NAME = "ibm_fez"
NODES = 156
SHOTS = 20000
PENS = [0.0, 0.01, 0.025, 0.05, 0.1]
VAGA_CENTER = 0.0
DEPTH_WEIGHT = 1.1
MAX_DEPTH = 20


def local_check():
    print("LOCAL CHECK FULL ROOT 156 SCALE V1 - bez IBM, bez kvote")
    print(f"NODES {NODES} | PENS {PENS} | SHOTS {SHOTS}")
    assert qp == 1
    assert int(BITOVI, 2) == 418
    assert NODES // 2 == 78
    print("VAGA: 78 = 78")
    print("LIJEVO: FEZ native stablo po kalibraciji")
    print("DESNO: BFS vaga stablo, vaga = FEZ - BFS, centar 0")
    print("UDAR: RX pen progresivno, centar iskljucen")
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
        edge_err[(v, u)] = err
    print(f"GRESKA GRANA: stvarno procitano {real}, fallback {fallback}")
    return readout, edge_err


def measured_center(backend, readout, edge_err):
    scores = {}
    for q in range(backend.num_qubits):
        gate = [e for (u, v), e in edge_err.items() if u == q]
        scores[q] = readout[q] + (sum(gate) / len(gate) if gate else 0.01)
    return min(scores, key=scores.get)


def tree_fez(backend, center, readout, edge_err):
    # LIJEVO: native fez, najmanja kalibracijska greska prva
    neighbors = {q: set() for q in range(backend.num_qubits)}
    for u, v in backend.coupling_map.get_edges():
        neighbors[u].add(v)
        neighbors[v].add(u)
    visited = [center]
    seen = {center}
    edges = []
    depth = {center: 0}
    heap = []
    for nxt in neighbors[center]:
        heapq.heappush(heap, ((edge_err[(center, nxt)] + readout[nxt]) * 100,
                              center, nxt))
    while heap and len(visited) < NODES:
        cost, parent, child = heapq.heappop(heap)
        if child in seen:
            continue
        seen.add(child)
        visited.append(child)
        edges.append((parent, child))
        depth[child] = depth[parent] + 1
        for nxt in neighbors[child]:
            if nxt not in seen:
                heapq.heappush(heap, ((edge_err[(child, nxt)] + readout[nxt]) * 100,
                                      child, nxt))
    return visited, edges, depth


def tree_bfs_vaga(backend, center, readout, edge_err):
    # DESNO: BFS vaga, vaga = FEZ - BFS, centar 0
    neighbors = {q: set() for q in range(backend.num_qubits)}
    for u, v in backend.coupling_map.get_edges():
        neighbors[u].add(v)
        neighbors[v].add(u)
    visited = [center]
    seen = {center}
    edges = []
    depth = {center: 0}
    heap = []

    def push(parent, child):
        child_depth = depth[parent] + 1
        fez = (edge_err[(parent, child)] + readout[child]) * 100.0
        bfs = (MAX_DEPTH - child_depth) * DEPTH_WEIGHT
        vaga = VAGA_CENTER + fez - bfs
        heapq.heappush(heap, (vaga, parent, child))

    for nxt in neighbors[center]:
        push(center, nxt)
    while heap and len(visited) < NODES:
        vaga, parent, child = heapq.heappop(heap)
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
    assert nule == jedinice == 78, f"VAGA GREŠKA 0={nule} 1={jedinice}"
    # Progresivni RX udar, centar iskljucen, cista nula referenca
    if pen > 0:
        for q in visited:
            if q != center:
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
    hamming = Counter()
    for state, count in counts.items():
        da = sum(1 for x, y in zip(state, a) if x != y)
        hamming[min(da, nodes - da)] += count
    mean_h = sum(k * v for k, v in hamming.items()) / total
    return {"population": pop, "parity": parity,
            "hamming_mean": mean_h}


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
    center = measured_center(backend, readout, edge_err)
    trees = {}
    for name, fn in (("FEZ", tree_fez), ("BFS", tree_bfs_vaga)):
        visited, edges, depth = fn(backend, center, readout, edge_err)
        trees[name] = (visited, edges, depth)
        print(f"{name} | CENTAR {center} | kubita {len(visited)} | "
              f"max dubina {max(depth.values())}")
    circuits = []
    meta = []
    for name in ("FEZ", "BFS"):
        visited, edges, depth = trees[name]
        for pen in PENS:
            circuits.append(build_circuit(backend, center, visited, edges, pen))
            meta.append((name, pen))
    pm = generate_preset_pass_manager(optimization_level=3, backend=backend,
                                      seed_transpiler=SEED)
    isa = [pm.run(c) for c in circuits]
    options = {
        "dynamical_decoupling": {"enable": True, "sequence_type": "XY4"},
        "twirling": {"enable_gates": True, "enable_measure": True},
    }
    sampler = SamplerV2(mode=backend, options=options)
    job = sampler.run(isa, shots=SHOTS)
    print(f"JOB {job.job_id()}")
    result = job.result()
    rows = []
    for (name, pen), pub in zip(meta, result):
        counts = pub.data.c.get_counts()
        visited = trees[name][0]
        m = metrics(counts, visited)
        print(f"{name} pen{pen}: pop {100*m['population']:.4f}% | "
              f"hamming {m['hamming_mean']:.2f}")
        rows.append({"side": name, "pen": pen, "counts": counts,
                     "metrics": m})
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    report = {"job_id": job.job_id(), "backend": BACKEND_NAME,
              "author": "Adi Karić 418", "center": center,
              "trees": {k: {"nodes": v[0], "edges": v[1],
                            "depth": {str(a): b for a, b in v[2].items()}}
                        for k, v in trees.items()},
              "pens": PENS, "shots": SHOTS, "rows": rows,
              "qp": qp, "bitovi": BITOVI, "root": ROOT}
    text = json.dumps(report, ensure_ascii=False)
    report["sha256"] = hashlib.sha256(text.encode()).hexdigest()
    name = f"full_root_156_scale_v1_{stamp}.json"
    with open(name, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False)
    print(f"SACUVANO {name}")
    print(f"SHA256 {report['sha256']}")
    print("qp = 1")


if __name__ == "__main__":
    main()
