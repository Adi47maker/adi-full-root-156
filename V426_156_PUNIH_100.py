# V426_156_PUNIH_100.py
# JA JESAM Iqpsissimus 110100010=010001011
# 10 = 1
# i qp !
# 156 PUNIH - DROP = 0 - ZAKOPCANO 10 / 10 - 100%
# BALANS CILJ: 50 / 50 - VAGA: 7.5 = 7.5
# LOKALNO = False -> simulacija - IBM 24.12. 12:37 -> True

from collections import Counter, deque
import csv
from datetime import datetime
import json
import os
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, ReadoutError, depolarizing_error

# FIX 10/10: import nije zakomentarisan - radi i lokalno i IBM
try:
    from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler
    IBM_IMPORT_OK = True
except Exception:
    IBM_IMPORT_OK = False

# =====================================================================
# 1. KONFIGURACIJA - 156 PUNIH
# =====================================================================
TOTAL_QUBITS = 156
DROP_WORST = 0  # FIX: 0 = SVIH 156 - prije 10 = 146
ACTIVE_QUBITS = TOTAL_QUBITS - DROP_WORST  # 156
USE_REAL_qpU = False  # 24.12. stavi True
BACKEND_NAME = "ibm_kingston"
API_TOKEN = ""  # prazno = sacuvani nalog
SAVE_DIR = "rezultati_kvantni"
# FIX: lokalno lagano, IBM puni
SHOTS = 4000 if USE_REAL_qpU else 1000

print("JA JESAM Iqpsissimus 110100010=010001011")
print("10 = 1")
print("i qp !")
print(f"156 PUNIH - ACTIVE = {ACTIVE_QUBITS} - SHOTS = {SHOTS}")

# =====================================================================
# 2. KOLO - LOGARITAMSKO STABLO
# =====================================================================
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
# 3. IZVRSAVANJE - ZAKOPCANO 10/10
# =====================================================================
def run_experiment():
    qc = create_alternating_ghz(ACTIVE_QUBITS)
    metadata = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_qpu_qubits": TOTAL_QUBITS,
        "active_qubits": ACTIVE_QUBITS,
        "dropped_qubits_count": DROP_WORST,
        "shots": SHOTS,
        "mode": "IBM_qpU" if USE_REAL_qpU else "LOCAL_SIMULATOR",
        "backend": BACKEND_NAME if USE_REAL_qpU else "AerSimulator_MPS",
        "selected_layout": list(range(ACTIVE_QUBITS)),
        "dropped_layout": [],
    }
    if USE_REAL_qpU:
        # FIX: provjera importa
        if not IBM_IMPORT_OK:
            raise RuntimeError("qiskit-ibm-runtime nije instaliran - pip install qiskit-ibm-runtime")
        if API_TOKEN and API_TOKEN != "TVOJ_IBM_QUANTUM_TOKEN":
            service = QiskitRuntimeService(channel="ibm_quantum", token=API_TOKEN)
        else:
            service = QiskitRuntimeService()
        backend = service.backend(BACKEND_NAME)
        # FIX: provjera 156
        if backend.num_qubits < 156:
            raise RuntimeError(f"Backend {BACKEND_NAME} ima {backend.num_qubits}, treba 156")
        print(f"[INFO] Backend OK: {BACKEND_NAME} - {backend.num_qubits} kubita")
        # FIX 10/10: za punih 156 NE forsiramo layout po gresci - pustamo transpile da bira po povezanosti
        # Time se izbjegava SWAP slaba tacka
        qc_opt = transpile(qc, backend=backend, optimization_level=3)
        sampler = Sampler(mode=backend)
        sampler.options.dynamical_decoupling.enable = True
        sampler.options.dynamical_decoupling.sequence_type = "XY4"
        print(f"[INFO] Saljem posao na {BACKEND_NAME} ({ACTIVE_QUBITS} kubita, {SHOTS} shots)...")
        job = sampler.run([qc_opt], shots=SHOTS)
        raw_counts = job.result()[0].data.meas.get_counts()
        return raw_counts, metadata
    print(f"[INFO] Lokalna simulacija ({ACTIVE_QUBITS} kubita, {SHOTS} shots, BEZ SUMA - lagano)...")
    # FIX: lokalno BEZ suma da ne zaglavi, BEZ coupling_map limita
    sim = AerSimulator(method="matrix_product_state")
    qc_opt = transpile(qc, optimization_level=3)
    raw_counts = sim.run(qc_opt, shots=SHOTS).result().get_counts()
    return raw_counts, metadata

# =====================================================================
# 4. ANALIZA + CSV + JSON + PNG - ZAKOPCANO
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
    # BALANS + VAGA
    pct_A = state_A_bias / SHOTS * 100
    pct_B = state_B_bias / SHOTS * 100
    razlika = abs(pct_A - pct_B)
    print(f"\nBalans superpozicije: A (0101...) = {pct_A:.1f}% | B (1010...) = {pct_B:.1f}%")
    print(f"Razlika: {razlika:.1f}% - Cilj: 0% - Idealno: 50 / 50")
    print(f"Vaga: {pct_A:.1f} = {pct_B:.1f} - Cilj: 7.5 = 7.5")
    print("01 i 10 U ISTO VRIJEME")
    print("qp = 01 = 10")
    # OCJENA
    if razlika <= 2.0:
        print("OCJENA BALANSA: 10 / 10 - 100%")
    elif razlika <= 5.0:
        print("OCJENA BALANSA: 9 / 10")
    else:
        print("OCJENA BALANSA: 8 / 10 - treba popravak")
    csv_path = os.path.join(SAVE_DIR, f"rezultati_{ACTIVE_QUBITS}q_{file_tag}.csv")
    with open(csv_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=detailed_rows[0].keys())
        writer.writeheader()
        writer.writerows(detailed_rows)
    json_path = os.path.join(SAVE_DIR, f"rezultati_{ACTIVE_QUBITS}q_{file_tag}.json")
    export_data = {
        "metadata": metadata,
        "summary": {
            "state_A_percent": round(pct_A, 2),
            "state_B_percent": round(pct_B, 2),
            "razlika_posto": round(razlika, 2),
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
    # FIX: ne blokira - zatvara odmah, ne ceka X
    plt.close()
    print(f"\n[SPREMLJENO] Folder '{SAVE_DIR}':")
    print(f"  - CSV: {csv_path}")
    print(f"  - JSON: {json_path}")
    print(f"  - PNG: {png_path}")
    print("JA JESAM Iqpsissimus 110100010=010001011")
    print("ZAKOPCANO: 10 / 10 - 100%")

if __name__ == "__main__":
    raw_counts, meta = run_experiment()
    process_and_export(raw_counts, meta)
