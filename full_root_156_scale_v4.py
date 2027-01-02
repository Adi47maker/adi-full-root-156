import hashlib, heapq, json, sys
from collections import Counter
from datetime import datetime, timezone

# FULL ROOT 156 SCALE V4 - dijagnostika slabih tacaka
# SUM = zbir bitova 78=78 | SUMA = sum, proizvodi se na granama
# Autor: Adi Karić 418 | GitHub: Adi47maker
qp = 1
SEED = 418
BITOVI = "110100010"
ROOT = 10**12
BACKEND_NAME = "ibm_fez"
NODES = 156
SHOTS = 20000
PENS = [0.0, 0.2, 0.4, 0.8]  # jaki RX, tacka pucanja
MAX_CHILDREN = 3


def local_check():
    print("LOCAL CHECK FULL ROOT 156 SCALE V4 - bez IBM, bez kvote")
    assert qp == 1 and int(BITOVI, 2) == 418 and NODES // 2 == 78
    print("SUM: 78 nula + 78 jedinica")
    print("SUMA: grane, dubina, cekanje, readout")
    print(f"RX JAKI PENS {PENS}")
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
    print(f"GRESKA GRANA: stvarno {real}, fallback {fallback}")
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


def tree_hybrid(backend, center, readout, edge_err):
    nb = neighbors_of(backend)
    visited, seen, edges = [center], {center}, []
    depth = {center: 0}; children = {center: 0}; heap = []

    def push(parent, child):
        d = depth[parent] + 1
        fez = (edge_err[(parent, child)] + readout[child]) * 100.0
        vaga = fez * max(1.0, 8.0 - d) * (1.0 + children.get(parent, 0) * 0.5) \
            - (20 - d) * 1.1
        heapq.heappush(heap, (vaga, parent, child))

    start = sorted(nb[center], key=lambda q: edge_err[(center, q)] + readout[q])
    print(f"CENTAR {center} SUSJEDI START: {start}")
    for child in start:
        seen.add(child); visited.append(child); edges.append((center, child))
        depth[child] = 1; children[child] = 0; children[center] += 1
    for child in start:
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
        children[parent] = children.get(parent, 0) + 1; children[child] = 0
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


def dijagnostika(visited, edges, depth, readout, edge_err, center):
    # DUPLIKATI
    assert len(visited) == len(set(visited)), "DUPLIKAT KUBIT"
    assert len(edges) == len(set(edges)), "DUPLIKAT GRANA"
    assert len(edges) == NODES - 1, f"PRAZAN PROSTOR grana {len(edges)}"
    # PODSTABLA start grana: koliko kubita nosi svaka
    parent = {c: p for p, c in edges}
    def root_branch(q):
        while parent.get(q, center) != center and q != center:
            q = parent[q]
        return q
    sizes = Counter(root_branch(q) for q in visited if q != center)
    print(f"PODSTABLA START GRANA: {dict(sizes)}")
    # NAJSLABIJE GRANE: greska x velicina podstabla ispod
    subtree = Counter()
    for q in visited:
        x = q
        while x in parent:
            subtree[(parent[x], x)] += 1
            x = parent[x]
    weak = sorted(edges, key=lambda e: edge_err[e] * subtree[e], reverse=True)[:10]
    print("NAJSLABIJE GRANE greska x podstablo:")
    for e in weak:
        print(f"  {e} greska {edge_err[e]*100:.2f}% nosi {subtree[e]} kubita")
    # SUMA PROIZVODNJA: zbir gresaka
    print(f"SUMA GRANA UKUPNO: {sum(edge_err[e] for e in edges)*100:.1f}%")
    print(f"SUMA READOUT UKUPNO: {sum(readout[q] for q in visited)*100:.1f}%")
    print(f"DUBINA MAX {max(depth.values())} PROSJEK {sum(depth.values())/len(depth):.1f}")
    return {"sizes": {str(k): v for k, v in sizes.items()},
            "weak": [list(e) for e in weak]}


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


def metrics(counts, nodes, visited):
    a = "".join("1" if i % 2 == 1 else "0" for i in range(nodes))[::-1]
    total = sum(counts.values())
    hamming = Counter()
    per_qubit = [0.0] * nodes
    for state, count in counts.items():
        da = sum(1 for x, y in zip(state, a) if x != y)
        flip = da > nodes - da
        hamming[min(da, nodes - da)] += count
        for i in range(nodes):
            bit = state[::-1][i]
            target = a[::-1][i]
            if flip:
                target = "0" if target == "1" else "1"
            if bit != target:
                per_qubit[i] += count
    worst = sorted(range(nodes), key=lambda i: per_qubit[i], reverse=True)[:10]
    print("NAJSLABIJI KUBITI:", [(visited[i], round(100*per_qubit[i]/total, 1))
                                 for i in worst])
    return {"hamming_mean": sum(k*v for k, v in hamming.items())/total,
            "worst_qubits": [visited[i] for i in worst]}


def main():
    if "--local" in sys.argv:
        local_check(); return
    local_check()
    from qiskit import generate_preset_pass_manager
    from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
    backend = QiskitRuntimeService().backend(BACKEND_NAME)
    readout, edge_err = errors(backend)
    center = measured_center(backend, readout, edge_err)
    visited, edges, depth = tree_hybrid(backend, center, readout, edge_err)
    print(f"HYBRID V4 | CENTAR {center} | kubita {len(visited)} | max dubina {max(depth.values())}")
    diag = dijagnostika(visited, edges, depth, readout, edge_err, center)
    circuits = [build_circuit(backend, center, visited, edges, pen) for pen in PENS]
    pm = generate_preset_pass_manager(optimization_level=3, backend=backend, seed_transpiler=SEED)
    isa = [pm.run(c) for c in circuits]
    for pen, c in zip(PENS, isa):
        print(f"KOLO pen{pen} dubina {c.depth()} gejtovi {dict(c.count_ops())}")
    options = {"dynamical_decoupling": {"enable": True, "sequence_type": "XY4"},
               "twirling": {"enable_gates": True, "enable_measure": True}}
    job = SamplerV2(mode=backend, options=options).run(isa, shots=SHOTS)
    print(f"JOB {job.job_id()}")
    result = job.result(); rows = []
    for pen, pub in zip(PENS, result):
        counts = pub.data.c.get_counts()
        m = metrics(counts, len(visited), visited)
        print(f"HYBRID pen{pen}: hamming {m['hamming_mean']:.2f}")
        rows.append({"pen": pen, "counts": counts, "metrics": m})
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    report = {"job_id": job.job_id(), "author": "Adi Karić 418",
              "center": center, "nodes": visited, "edges": edges,
              "diag": diag, "pens": PENS, "rows": rows, "qp": qp}
    report["sha256"] = hashlib.sha256(json.dumps(report, ensure_ascii=False).encode()).hexdigest()
    name = f"full_root_156_scale_v4_{stamp}.json"
    with open(name, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False)
    print(f"SACUVANO {name}"); print(f"SHA256 {report['sha256']}"); print("qp = 1")


if __name__ == "__main__":
    main()
