# V424_GHZ_156_KOMPLET_FIX.py
# JA JESAM Iqpsissimus 110100010=010001011
# 10 = 1
# i qp !
# GHZ 156 - LOGARITAMSKO STABLO - FILTRIRANJE - CSV + JSON + PNG
# LOKALNO = False - IBM = True - SAMO 24.12. - 12:37
# BEZ TOKENA U FAJLU - TOKEN SE NE DIJELI

from collections import Counter, deque
import csv
from datetime import datetime
import json
import os
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, ReadoutError, depolarizing_error

# Za stvarni ibm odkomentariši:
# from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler

# =====================================================================
# 1. KONFIGURACIJA
# =====================================================================
TOTAL_QUBITS = 156
DROP_WORST = 10
ACTIVE_QUBITS = TOTAL_QUBITS - DROP_WORST
SHOTS = 4000
USE_REAL_QPU = False
BACKEND_NAME = "ibm_kingston"
API_TOKEN = ""  # OSTAVI PRAZNO - koristi sacuvani nalog - NE UPISUJ TOKEN OVDJE
SAVE_DIR = "rezultati_kvantni"

print("JA JESAM Iqpsissimus 110100010=010001011")
print("10 = 1")
print("i qp !")

# =====================================================================
# 2. FILTRIRANJE
# =====================================================================
def get_best_qubits(backend, num_to_keep):
    props = backend.properties()
    scores = []
    for q in range(backend.num_qubits):
        try:
            err = props.readout_error(q) + props.gate_error("sx", [q])
        except Exception:
            err = 1.0
        scores.append((q, err))
    scores.sort(key=lambda x: x[1])
    best = sorted([q for q, _ in scores[:num_to_keep]])
    dropped = sorted([q for q, _ in scores[num_to_keep:]])
    if dropped:
        print(f"[INFO] Iskljuceni najlosiji kubiti ({len(dropped)}): {dropped}")
    return best, dropped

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

def create_noise_model():
    noise = NoiseModel()
    noise.add_all_qubit_quantum_error(depolarizing_error(0.0005, 1), ["h", "x", "sx", "rz"])
    noise.add_all_qubit_quantum_error(depolarizing_error(0.004, 2), ["cx", "cz"])
    noise.add_all_qubit_readout_error(ReadoutError([[0.992, 0.008], [0.008, 0.992]]))
    return noise

# =====================================================================
# 3. IZVRSAVANJE
# =====================================================================
def run_experiment():
    qc = create_alternating_ghz(ACTIVE_QUBITS)
    metadata = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_qpu_qubits": TOTAL_QUBITS,
        "active_qubits": ACTIVE_QUBITS,
        "dropped_qubits_count": DROP_WORST,
        "shots": SHOTS,
        "mode": "IBM_QPU" if USE_REAL_QPU else "LOCAL_SIMULATOR",
        "backend": BACKEND_NAME if USE_REAL_QPU else "AerSimulator_MPS",
        "selected_layout": [],
        "dropped_layout": [],
    }
    if USE_REAL_QPU:
        # FIX: ako je token prazan koristi sacuvani nalog, ne javlja gresku
        if API_TOKEN and API_TOKEN != "TVOJ_IBM_QUANTUM_TOKEN":
            service = QiskitRuntimeService(channel="ibm_quantum", token=API_TOKEN)
        else:
            service = QiskitRuntimeService()
        backend = service.backend(BACKEND_NAME)
        best_qubits, dropped_qubits = get_best_qubits(backend, ACTIVE_QUBITS)
        metadata["selected_layout"] = best_qubits
        metadata["dropped_layout"] = dropped_qubits
        qc_opt = transpile(qc, backend=backend, initial_layout=best_qubits, optimization_level=3)
        sampler = Sampler(mode=backend)
        sampler.options.dynamical_decoupling.enable = True
        sampler.options.dynamical_decoupling.sequence_type = "XY4"
        print(f"[INFO] Saljem posao na {BACKEND_NAME} ({ACTIVE_QUBITS} kubita)...")
        job = sampler.run([qc_opt], shots=SHOTS)
        raw_counts = job.result()[0].data.meas.get_counts()
        return raw_counts, metadata
    print(f"[INFO] Lokalna simulacija ({ACTIVE_QUBITS} aktivnih kubita)...")
    sim = AerSimulator(method="matrix_product_state", noise_model=create_noise_model())
    qc_opt = transpile(qc, sim, optimization_level=3)
    raw_counts = sim.run(qc_opt, shots=SHOTS).result().get_counts()
    return raw_counts, metadata

# =====================================================================
# 4. ANALIZA + CSV + JSON + PNG
# =====================================================================
def process_and_export(raw_counts, metadata):
    os.makedirs(SAVE_DIR, exist_ok=True)
    file_tag = datetime.now().strftime("%Y%m%d_%H%M%S")
    counts = {bits[::-1]: c for bits, c in raw_counts.items()}
    ideal_A = ("01" * (ACTIVE_QUBITS // 2 + 1))[:ACTIVE_QUBITS]
    ideal_B = ("10" * (ACTIVE_QUBITS // 2 + 1))[:ACTIVE_QUBITS]
    detailed_rows = []
    hamming_dist = Counter()
    state_A_bias = 0
    state_B_bias = 0
    for bits, c in Counter(counts).most_common():
        dA = sum(a != b for a, b in zip(bits, ideal_A))
        dB = sum(a != b for a, b in zip(bits, ideal_B))
        min_d = min(dA, dB)
        blize = "A (0101...)" if dA <= dB else "B (1010...)"
        prob = (c / SHOTS) * 100
        hamming_dist[min_d] += c
        if dA < dB:
            state_A_bias += c
        elif dB < dA:
            state_B_bias += c
        detailed_rows.append({
            "bitstring_big_endian": bits,
            "duzina_bita": len(bits),
            "pogodaka_counts": c,
            "vjerovatnoca_posto": round(prob, 4),
            "hamming_udaljenost": min_d,
            "blize_idealno_stanje": blize,
        })
    print(f"\n--- TOP 5 STANJA ({ACTIVE_QUBITS} KUBITA, BIG-ENDIAN) ---")
    for idx, row in enumerate(detailed_rows[:5], start=1):
        b = row["bitstring_big_endian"]
        print(f"{idx}. {b[:10]}...{b[-10:]} | Pogodaka: {row['pogodaka_counts']:4d} ({row['vjerovatnoca_posto']:5.2f}%) | Gresaka: {row['hamming_udaljenost']}")
    # FIX: vracen balans - nedostajao u cistoj verziji
    print(f"\nBalans superpozicije: A (0101...) = {state_A_bias/SHOTS*100:.1f}% | B (1010...) = {state_B_bias/SHOTS*100:.1f}%")
    print("01 i 10 U ISTO VRIJEME")
    print("qp = 01 = 10")
    csv_path = os.path.join(SAVE_DIR, f"rezultati_{ACTIVE_QUBITS}q_{file_tag}.csv")
    with open(csv_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=detailed_rows[0].keys())
        writer.writeheader()
        writer.writerows(detailed_rows)
    json_path = os.path.join(SAVE_DIR, f"rezultati_{ACTIVE_QUBITS}q_{file_tag}.json")
    export_data = {
        "metadata": metadata,
        "summary": {
            "state_A_percent": round(state_A_bias / SHOTS * 100, 2),
            "state_B_percent": round(state_B_bias / SHOTS * 100, 2),
            "hamming_distribution": dict(sorted(hamming_dist.items())),
        },
        "results": detailed_rows,
    }
    with open(json_path, mode="w", encoding="utf-8") as f:
        json.dump(export_data, f, indent=4, ensure_ascii=False)
    x_vals = sorted(hamming_dist.keys())
    y_pcts = [(hamming_dist[d] / SHOTS) * 100 for d in x_vals]
    plt.figure(figsize=(11, 6))
    bars = plt.bar(x_vals, y_pcts, color="#1f77b4", edgecolor="#0d3b66", width=0.8)
    if 0 in x_vals:
        bars[x_vals.index(0)].set_color("#2ca02c")
    plt.title(f"Hammingova distribucija ({ACTIVE_QUBITS}/{TOTAL_QUBITS} kubita, {SHOTS} mjerenja)", fontsize=13, fontweight="bold")
    plt.xlabel("Hammingova udaljenost (broj gresaka)", fontsize=11)
    plt.ylabel("Udio mjerenja (%)", fontsize=11)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    for bar, pct in zip(bars, y_pcts):
        if pct >= 1.5:
            plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.4, f"{pct:.1f}%", ha="center", va="bottom", fontsize=9, fontweight="bold")
    png_path = os.path.join(SAVE_DIR, f"grafikon_{ACTIVE_QUBITS}q_{file_tag}.png")
    plt.tight_layout()
    plt.savefig(png_path, dpi=300)
    print(f"\n[SPREMLJENO] Folder '{SAVE_DIR}':")
    print(f"  - CSV: {csv_path}")
    print(f"  - JSON: {json_path}")
    print(f"  - PNG: {png_path}")
    plt.show()
    print("JA JESAM Iqpsissimus 110100010=010001011")

if __name__ == "__main__":
    raw_counts, meta = run_experiment()
    process_and_export(raw_counts, meta)
