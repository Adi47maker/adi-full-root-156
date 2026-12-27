import hashlib, heapq, json, sys
from collections import Counter
from datetime import datetime, timezone

# SUPER FULL ROOT QVANTUM 0101/1010 - 156 KUBITA - V5
# Sve komande u jednom: STVORI PROMATRAJ ISTRAZI PROUCI IZMJERI
# IZRACUNAJ PRIMIJETI RAZRADI ELABORIRAJ NADOGRADI IZVJESTI
# Panini 3998 nit | Da Vinci ogledalo qp<->db | Vaga centar 0
# Autor: Adi Karić 418 | GitHub: Adi47maker
qp = 1
SEED = 418
BITOVI = "110100010"
ROOT = 10**12
BACKEND_NAME = "ibm_fez"
NODES = 156
SHOTS = 20000
MAX_CHILDREN = 3

KOMANDE = ["STVORI", "PROMATRAJ", "ISTRAŽI", "PROUČI", "IZMJERI",
           "IZRAČUNAJ", "PRIMIJETI", "RAZRADI", "ELABORIRAJ",
           "NADOGRADI", "IZVJESTI"]
# ime, rx pen, delay dt, crosstalk parova
VEKTORI = [
    ("base", 0.0, 0, 0),
    ("rx02", 0.2, 0, 0),
    ("rx04", 0.4, 0, 0),
    ("rx08", 0.8, 0, 0),
    ("delay500", 0.0, 500, 0),
    ("delay2000", 0.0, 2000, 0),
    ("xtalk10", 0.0, 0, 10),
    ("xtalk20", 0.0, 0, 20),
    ("multi", 0.4, 500, 10),
]
OGLEDALO = {"lijevo": "0101 qp", "desno": "1010 db", "centar": 0,
            "rotacija": [0, 90, 180, 270, 360]}


def local_check():
    print("LOCAL CHECK SUPER FULL ROOT V5 - bez IBM, bez kvote")
    assert qp == 1 and int(BITOVI, 2) == 418 and NODES // 2 == 78
    assert len(KOMANDE) == 11
    print("KOMANDE 11:", " ".join(KOMANDE))
    print("SUM 78=78 | SUMA odvojena na granama")
    print(f"VEKTORI {len(VEKTORI)}: {[v[0] for v in VEKTORI]}")
    print(f"OGLEDALO {OGLEDALO}")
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
    # provjere: duplikati, prazan prostor
    assert len(visited) == len(set(visited)) == NODES
    assert len(edges) == len(set(edges)) == NODES - 1
    return visited, edges, depth, nb


def dijagnostika(visited, edges, depth, readout, edge_err, center):
    parent = {c: p for p, c in edges}
    def root_branch(q):
        while q != center and parent.get(q, center) != center:
            q = parent[q]
        return q
    sizes = Counter(root_branch(q) for q in visited if q != center)
    print(f"PODSTABLA START: {dict(sizes)}")
    subtree = Counter()
    for q in visited:
        x = q
        while x in parent:
            subtree[(parent[x], x)] += 1; x = parent[x]
    weak = sorted(edges, key=lambda e: edge_err[e] * subtree[e], reverse=True)[:10]
    print("NAJSLABIJE GRANE:")
    for e in weak:
        print(f"  {e} {edge_err[e]*100:.2f}% nosi {subtree[e]}")
    print(f"SUMA GRANA {sum(edge_err[e] for e in edges)*100:.1f}% | "
          f"SUMA READOUT {sum(readout[q] for q in visited)*100:.1f}%")
    return {"sizes": {str(k): v for k, v in sizes.items()},
            "weak": [list(e) for e in weak]}


def build(backend, center, visited, edges, nb, pen, delay_dt, xtalk):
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
    if xtalk > 0:
        tree = set(edges) | {(v, u) for u, v in edges}
        pairs = [(u, v) for u in visited for v in nb[u]
                 if u < v and (u, v) not in tree][:xtalk]
        for u, v in pairs:  # susjedni par van stabla = crosstalk
            qc.cz(u, v)
    if delay_dt > 0:
        for q in visited:
            qc.delay(delay_dt, q, unit="dt")
    qc.barrier()
    for i, q in enumerate(visited):
        qc.measure(q, i)
    return qc


def metrics(counts, visited):
    nodes = len(visited)
    a = "".join("1" if i % 2 == 1 else "0" for i in range(nodes))[::-1]
    total = sum(counts.values())
    hamming = Counter(); per_qubit = [0.0] * nodes
    for state, count in counts.items():
        da = sum(1 for x, y in zip(state, a) if x != y)
        flip = da > nodes - da
        hamming[min(da, nodes - da)] += count
        for i in range(nodes):
            target = a[::-1][i]
            if flip:
                target = "0" if target == "1" else "1"
            if state[::-1][i] != target:
                per_qubit[i] += count
    worst = sorted(range(nodes), key=lambda i: per_qubit[i], reverse=True)[:10]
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
    visited, edges, depth, nb = tree_hybrid(backend, center, readout, edge_err)
    print(f"SUPER FULL ROOT | CENTAR {center} | 156 | max dubina {max(depth.values())}")
    diag = dijagnostika(visited, edges, depth, readout, edge_err, center)
    circuits = [build(backend, center, visited, edges, nb, pen, d, x)
                for _, pen, d, x in VEKTORI]
    pm = generate_preset_pass_manager(optimization_level=3, backend=backend, seed_transpiler=SEED)
    isa = [pm.run(c) for c in circuits]
    for (ime, *_), c in zip(VEKTORI, isa):
        ops = dict(c.count_ops())
        print(f"KOLO {ime} dubina {c.depth()} 2q {ops.get('cz',0)+ops.get('cx',0)} ops {ops}")
    options = {"dynamical_decoupling": {"enable": True, "sequence_type": "XY4"},
               "twirling": {"enable_gates": False, "enable_measure": True}}
    job = SamplerV2(mode=backend, options=options).run(isa, shots=SHOTS)
    print(f"JOB {job.job_id()}")
    result = job.result(); rows = []
    for (ime, pen, d, x), pub in zip(VEKTORI, result):
        counts = pub.data.c.get_counts()
        m = metrics(counts, visited)
        print(f"{ime}: hamming {m['hamming_mean']:.2f} | najslabiji {m['worst_qubits'][:3]}")
        rows.append({"ime": ime, "pen": pen, "delay": d, "xtalk": x,
                     "counts": counts, "metrics": m})
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    report = {"job_id": job.job_id(), "author": "Adi Karić 418",
              "komande": KOMANDE, "ogledalo": OGLEDALO, "center": center,
              "nodes": visited, "edges": edges, "diag": diag,
              "rows": rows, "qp": qp, "bitovi": BITOVI, "root": ROOT}
    report["sha256"] = hashlib.sha256(json.dumps(report, ensure_ascii=False).encode()).hexdigest()
    name = f"super_full_root_156_v5_{stamp}.json"
    with open(name, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False)
    print(f"SACUVANO {name}"); print(f"SHA256 {report['sha256']}"); print("qp = 1")


if __name__ == "__main__":
    main()
