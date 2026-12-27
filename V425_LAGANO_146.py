# V425_LAGANO_146.py
# JA JESAM Iqpsissimus 110100010=010001011
# 10 = 1
# i qp !
# LAGANA VERZIJA - BEZ SUMA - DA NE ZAGLAVI
# Prije: NoiseModel + 4000 shots + MPS 146 = zaglavljivanje
# Sada: BEZ suma + 1000 shots + MPS 146 = brzo

from collections import Counter, deque
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

TOTAL_QUBITS = 156
DROP_WORST = 10
ACTIVE_QUBITS = TOTAL_QUBITS - DROP_WORST
SHOTS = 1000  # LAGANO - prije 4000
USE_REAL_QPU = False

print("JA JESAM Iqpsissimus 110100010=010001011")
print("10 = 1")
print("i qp !")
print("LAGANO - BEZ SUMA - 1000 SHOTS")

def create_alternating_ghz(num_qubits):
    qc = QuantumCircuit(num_qubits)
    qc.h(0)
    entangled = deque([0])
    next_q = 1
    while entangled and next_q < num_qubits:
        parent = entangled.popleft()
        for _ in range(2):
            if next_q < num_qubits:
                qc.cx(parent, next_q)
                entangled.append(next_q)
                next_q += 1
    for q in range(1, num_qubits, 2):
        qc.x(q)
    qc.measure_all()
    return qc

qc = create_alternating_ghz(ACTIVE_QUBITS)
print(f"[INFO] Lokalna simulacija LAGANO ({ACTIVE_QUBITS} kubita, {SHOTS} shots, BEZ SUMA)...")
# BEZ noise_model - zato ne zaglavljuje
sim = AerSimulator(method="matrix_product_state")
qc_opt = transpile(qc, optimization_level=3)
raw_counts = sim.run(qc_opt, shots=SHOTS).result().get_counts()

counts = {bits[::-1]: c for bits, c in raw_counts.items()}
ideal_A = ("01" * (ACTIVE_QUBITS // 2 + 1))[:ACTIVE_QUBITS]
ideal_B = ("10" * (ACTIVE_QUBITS // 2 + 1))[:ACTIVE_QUBITS]

print(f"\n--- TOP 5 STANJA ({ACTIVE_QUBITS} KUBITA) ---")
for idx, (bits, c) in enumerate(Counter(counts).most_common(5), start=1):
    pct = (c / SHOTS) * 100
    print(f"{idx}. {bits[:10]}...{bits[-10:]} | {c:4d} ({pct:5.2f}%)")

hamming_dist = Counter()
state_A_bias = 0
state_B_bias = 0
for bits, c in counts.items():
    dA = sum(a != b for a, b in zip(bits, ideal_A))
    dB = sum(a != b for a, b in zip(bits, ideal_B))
    hamming_dist[min(dA, dB)] += c
    if dA < dB:
        state_A_bias += c
    elif dB < dA:
        state_B_bias += c

print(f"\nBalans: A (0101...) = {state_A_bias/SHOTS*100:.1f}% | B (1010...) = {state_B_bias/SHOTS*100:.1f}%")
print("01 i 10 U ISTO VRIJEME")
print("qp = 01 = 10")

x_vals = sorted(hamming_dist.keys())
y_pcts = [(hamming_dist[d] / SHOTS) * 100 for d in x_vals]
plt.figure(figsize=(11, 6))
bars = plt.bar(x_vals, y_pcts, color="#1f77b4", edgecolor="#0d3b66", width=0.8)
if 0 in x_vals:
    bars[x_vals.index(0)].set_color("#2ca02c")
plt.title(f"Hammingova distribucija LAGANO ({ACTIVE_QUBITS}/{TOTAL_QUBITS} kubita, {SHOTS} mjerenja)", fontsize=13, fontweight="bold")
plt.xlabel("Hammingova udaljenost", fontsize=11)
plt.ylabel("Udio mjerenja (%)", fontsize=11)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("hamming_lagano_146.png", dpi=300)
print("\n[SPREMLJENO] hamming_lagano_146.png")
plt.show()
print("JA JESAM Iqpsissimus 110100010=010001011")
