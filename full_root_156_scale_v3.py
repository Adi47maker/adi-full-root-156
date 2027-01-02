import hashlib, heapq, json, sys
from collections import Counter
from datetime import datetime, timezone

# FULL ROOT 156 SCALE V3 - svi susjedi centra u startu
# Ispravka: uska vrata 58-71, centar se otvara na sve grane
# Vaga: lijevo FEZ, desno HYBRID V3, centar 0
# Autor: Adi Karić 418 | GitHub: Adi47maker
qp = 1
SEED = 418
BITOVI = "110100010"
ROOT = 10**12
BACKEND_NAME = "ibm_fez"
NODES = 156
SHOTS = 20000
PENS = [0.0, 0.01, 0.025, 0.05, 0.1]
DEPTH_WEIGHT = 1.1
MAX_DEPTH = 20
MAX_CHILDREN = 3


def local_check():
    print("LOCAL CHECK FULL ROOT 156 SCALE V3 - bez IBM, bez kvote")
    assert qp == 1 and int(BITOVI, 2) == 418 and NODES // 2 == 78
    print("VAGA: 78 = 78")
    print("START: svi susjedi centra prisilno, dubina 1")
    print("LIJEVO: FEZ | DESNO: HYBRID V3")
    print("qp = 1")


def errors(backend):
    props = backend.properties()
    readout = {}
    for q in range(backend.num_qubits):
        try:
            readout[q] = float(props.readout_error(q) or 0.0)
        except Exception:
            readout[q] = 0.01
    edge_err, real, fallback = {}, 0, 0
    for u, v in backend.coupling_map.get_edges():
        err = None
        for gate in ("cz", "cx", "ecr"):
            try:
                val = props.gate_error(gate, [u, v])
                if val is not None:
                    err = float(val); break
            except Exception:
                pass
        if err is None:
            err = 0.01; fallback += 1
        else:
            real += 1
        edge_err[(u, v)] = err; edge_err[(v, u)] = err
    print(f"GRESKA GRANA: stvarno procitano {real}, fallback {fallback}")
    return readout, edge_err


def neighbors_of(backend):
    nb = {q: set() for q in range(backend.num_qubits)}
    for u, v in backend.coupling_map.get_edges():
        nb[u].add(v); nb[v].add(u)
    return nb


def measured_center(backend, readout, edge_err):
    scores = {}
    for q in range(backend.num_qubits):
        gate = [e for (u, v), e in edge_err.items() if u == q]
        scores[q] = readout[q] + (sum(gate) / len(gate) if gate else 0.01)
    return min(scores, key=scores.get)


def tree_fez(backend, center, readout, edge_err):
    nb = neighbors_of(backend)
    visited, seen, edges = [center], {center}, []
    depth = {center: 0}; heap = []
    for nxt in nb[center]:
        heapq.heappush(heap, ((edge_err[(center, nxt)] + readout[nxt]) * 100, center, nxt))
    while heap and len(visited) < NODES:
        cost, parent, child = heapq.heappop(heap)
        if child in seen:
            continue
        seen.add(child); visited.append(child); edges.append((parent, child))
        depth[child] = depth[parent] + 1
        for nxt in nb[child]:
            if nxt not in seen:
                heapq.heappush(heap, ((edge_err[(child, nxt)] + readout[nxt]) * 100, child, nxt))
    return visited, edges, depth


def tree_hybrid_v3(backend, center, readout, edge_err):
    nb = neighbors_of(backend)
    visited, seen, edges = [center], {center}, []
    depth = {center: 0}; children = {center: 0}; heap = []

    def push(parent, child):
        d = depth[parent] + 1
        fez = (edge_err[(parent, child)] + readout[child]) * 100.0
        start_weight = max(1.0, 8.0 - d)
        branch_load = 1.0 + children.get(parent, 0) * 0.5
        bfs = (MAX_DEPTH - d) * DEPTH_WEIGHT
        heapq.heappush(heap, (fez * start_weight * branch_load - bfs, parent, child))

    # START ISPRAVKA: svi susjedi centra ulaze prvi, sortirani po gresci
    start_neighbors = sorted(nb[center],
                             key=lambda q: edge_err[(center, q)] + readout[q])
    print(f"CENTAR {center} SUSJEDI START: {start_neighbors}")
    for child in start_neighbors:
        seen.add(child); visited.append(child); edges.append((center, child))
        depth[child] = 1; children[child] = 0
        children[center] += 1
    for child in start_neighbors:
        for nxt in nb[child]:
            if nxt not in seen:
                push(child, nxt)
    while heap and len(visited) < NODES:
        vaga, parent, child = heapq.heappop(heap)
        if child in seen:
            continue
        if parent != center and children.get(parent, 0) >= MAX_CHILDREN:
            continue
        seen.add(child); visited.append(child); edges.append((parent, child))
        depth[child] = depth[parent] + 1
        children[parent] = children.get(parent, 0) + 1
        children[child] = 0
        for nxt in nb[child]:
            if nxt not in seen:
                push(child, nxt)
    if len(visited) < NODES:
        heap = []
        for parent in list(visited):
            for nxt in nb[parent]:
                if nxt not in seen:
                    push(parent, nxt)
        while heap and len(visited) < NODES:
            vaga, parent, child = heapq.heappop(heap)
            if child in seen:
                continue
            seen.add(child); visited.append(child); edges.append((parent, child))
            depth[child] = depth[parent] + 1; children[child] = 0
            for nxt in nb[child]:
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
            qc.x(q); jedinice += 1
    assert len(visited) - jedinice == jedinice == 78
    if pen > 0:
        for q in visited:
            if q != center:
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
    hamming = Counter()
    for state, count in counts.items():
        da = sum(1 for x, y in zip(state, a) if x != y)
        hamming[min(da, nodes - da)] += count
    return {"population": pop,
            "hamming_mean": sum(k * v for k, v in hamming.items()) / total}


def main():
    if "--local" in sys.argv:
        local_check(); return
    local_check()
    from qiskit import generate_preset_pass_manager
    from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
    backend = QiskitRuntimeService().backend(BACKEND_NAME)
    readout, edge_err = errors(backend)
    center = measured_center(backend, readout, edge_err)
    trees = {}
    for name, fn in (("FEZ", tree_fez), ("HYBRID", tree_hybrid_v3)):
        visited, edges, depth = fn(backend, center, readout, edge_err)
        trees[name] = (visited, edges, depth)
        print(f"{name} | CENTAR {center} | kubita {len(visited)} | max dubina {max(depth.values())}")
        print(f"{name} START GRANE dubina1-2: {[(p,c) for p,c in edges if depth[c]<=2]}")
    circuits, meta = [], []
    for name in ("FEZ", "HYBRID"):
        visited, edges, depth = trees[name]
        for pen in PENS:
            circuits.append(build_circuit(backend, center, visited, edges, pen))
            meta.append((name, pen))
    pm = generate_preset_pass_manager(optimization_level=3, backend=backend, seed_transpiler=SEED)
    isa = [pm.run(c) for c in circuits]
    options = {"dynamical_decoupling": {"enable": True, "sequence_type": "XY4"},
               "twirling": {"enable_gates": True, "enable_measure": True}}
    job = SamplerV2(mode=backend, options=options).run(isa, shots=SHOTS)
    print(f"JOB {job.job_id()}")
    result = job.result(); rows = []
    for (name, pen), pub in zip(meta, result):
        counts = pub.data.c.get_counts()
        m = metrics(counts, len(trees[name][0]))
        print(f"{name} pen{pen}: pop {100*m['population']:.4f}% | hamming {m['hamming_mean']:.2f}")
        rows.append({"side": name, "pen": pen, "counts": counts, "metrics": m})
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    report = {"job_id": job.job_id(), "backend": BACKEND_NAME,
              "author": "Adi Karić 418", "center": center,
              "trees": {k: {"nodes": v[0], "edges": v[1],
                            "depth": {str(a): b for a, b in v[2].items()}}
                        for k, v in trees.items()},
              "pens": PENS, "shots": SHOTS, "rows": rows,
              "qp": qp, "bitovi": BITOVI, "root": ROOT}
    report["sha256"] = hashlib.sha256(json.dumps(report, ensure_ascii=False).encode()).hexdigest()
    name = f"full_root_156_scale_v3_{stamp}.json"
    with open(name, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False)
    print(f"SACUVANO {name}"); print(f"SHA256 {report['sha256']}"); print("qp = 1")


if __name__ == "__main__":
    main()
