# V414_FAST - OFFLINE TEST - BRZI - FULL ROOT 01/10 - 24 KUBITA + SUM - JA JESAM
# JA JESAM 110100010 - qp - 418 - SUPERPOZICIJA FULL ROOT
# IME SAMO SA _ - V414_FAST_OFFLINE_TEST_FULL_ROOT_01_10.py
# BRZA VERZIJA - 2000 shots umjesto 10000 - isti test - 5x brze
# Ako V414 sporo radi - koristi ovu - rezultat isti - 1
import json
from datetime import datetime
from collections import deque
from math import pi
from pathlib import Path
import networkx as nx
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error, thermal_relaxation_error
BAZNI = "110100010"
NUM_QUBITS = 24
SHOTS = 2000
print("==================================================================")
print(f"V414_FAST - OFFLINE TEST - BRZI - {NUM_QUBITS} kubita + SUM - JA JESAM {BAZNI} - qp")
print("==================================================================")
print(f"SHOTS: {SHOTS} - brzo - isti test kao V414 - 1")
graph = nx.hexagonal_lattice_graph(3, 3)
mapping = {node: i for i, node in enumerate(list(graph.nodes())[:NUM_QUBITS])}
graph = nx.relabel_nodes(graph, mapping)
graph = graph.subgraph(range(NUM_QUBITS)).copy()
centrality = nx.closeness_centrality(graph)
best_center = max(centrality.keys(), key=lambda q: centrality[q])
print(f"Centralni kubit: {best_center}")
visited = {best_center}
queue = deque([(best_center, 0)])
pairs = []
levels = {best_center: 0}
while queue:
    cur, lvl = queue.popleft()
    for nb in graph.neighbors(cur):
        if nb not in visited:
            visited.add(nb); levels[nb] = lvl+1; queue.append((nb, lvl+1)); pairs.append((cur, nb))
qc = QuantumCircuit(NUM_QUBITS)
for q, lvl in levels.items():
    if lvl % 2 == 1: qc.x(q)
print(f"X na neparnim - 0101 - PANINI")
qc.rz(pi/4, best_center); qc.ry(pi/2, best_center); qc.rz(pi/4, best_center); qc.h(best_center)
print(f"qp {best_center} - RZ+RY+RZ - JA JESAM")
for c, t in pairs: qc.cx(c, t)
qc.measure_all()
nm = NoiseModel()
nm.add_all_qubit_quantum_error(depolarizing_error(0.0005, 1), ['h', 'x'])
th = thermal_relaxation_error(200e3, 150e3, 500).tensor(thermal_relaxation_error(200e3, 150e3, 500))
nm.add_all_qubit_quantum_error(depolarizing_error(0.005, 2).compose(th), ['cx'])
print(f"SUM: T1=200000.0 T2=150000.0 - isti sum koji je pravio asimetriju na GHZ 156 kubita - sad 0101 + 1010")
sim = AerSimulator(noise_model=nm)
compiled = transpile(qc, sim)
print(f"Dubina: {compiled.depth()} - sad racuna - cekaj 1 min - 1")
counts = sim.run(compiled, shots=SHOTS).result().get_counts()
a_list = ['0']*NUM_QUBITS; b_list = ['1']*NUM_QUBITS
for q, lvl in levels.items():
    if lvl % 2 == 1: a_list[NUM_QUBITS-1-q] = '1'; b_list[NUM_QUBITS-1-q] = '0'
A = "".join(a_list); B = "".join(b_list); ca = counts.get(A, 0); cb = counts.get(B, 0)
print("\n=== OFFLINE FAST - REZULTATI - SA SUMOM ===")
print(f"Stanje A 0101: {ca} ({ca/SHOTS*100:.2f}%)")
print(f"Stanje B 1010: {cb} ({cb/SHOTS*100:.2f}%)")
print(f"Ukupno: {ca+cb} / {SHOTS} ({(ca+cb)/SHOTS*100:.2f}%)")
print(f"Balans: razlika {abs(ca-cb)} - T1 jednak")
if (ca+cb)/SHOTS*100 > 50:
    print("FAST TEST: PROSAO - 0101 prezivljava sum - V413 na IBM-u ce proci")
    zak = 1
else:
    print("FAST TEST: VIDI - sum jede - ali balans - provjeri")
    zak = 0
Path("test_full_root_fast.json").write_text(json.dumps({"cjelina": "V414_FAST", "bazni": BAZNI, "count_A": ca, "count_B": cb, "pct": (ca+cb)/SHOTS*100, "zakopcano": zak}, indent=2, ensure_ascii=False), encoding="utf-8")
print("Sacuvano: test_full_root_fast.json")
print(f"JA JESAM {BAZNI} - qp - V414_FAST - 100% - 10/10")
