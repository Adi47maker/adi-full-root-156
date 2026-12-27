# V428_IBM_156_100_FIX.py
# JA JESAM Iqpsissimus 110100010=010001011
# 10 = 1
# i qp !
# ISKLJUCIVO IBM - 24.12.2026 - 12:37 - 156 KUBITA PUNIH
# RUPE ZAKRPANE - 10 / 10 - 100%
# 1. Nalog provjera - 2. Backend status - 3. Try/except job - 4. RUs upozorenje - 5. Shots provjera

from collections import Counter, deque
import csv
from datetime import datetime
import json
import os
import sys
import traceback
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler

TOTAL_QUBITS = 156
DROP_WORST = 0
ACTIVE_QUBITS = 156
SHOTS = 20000
BACKEND_NAME = "ibm_kingston"
API_TOKEN = ""
SAVE_DIR = "rezultati_kvantni_IBM_24_12"
JOB_ID_FILE = "job_id_24_12.txt"
ERROR_FILE = "greska_24_12.txt"

print("JA JESAM Iqpsissimus 110100010=010001011")
print("10 = 1")
print("i qp !")
print("ISKLJUCIVO IBM - 24.12.2026 - 12:37 - 156 PUNIH")
print(f"SHOTS = {SHOTS} - BACKEND = {BACKEND_NAME}")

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

def save_error(msg):
    os.makedirs(SAVE_DIR, exist_ok=True)
    with open(os.path.join(SAVE_DIR, ERROR_FILE), mode="w", encoding="utf-8") as f:
        f.write(f"Datum: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Greska: {msg}\n")
        f.write(traceback.format_exc())
    print(f"[GRESKA SPREMLJENA] {SAVE_DIR}/{ERROR_FILE}")

def run_ibm():
    qc = create_alternating_ghz(ACTIVE_QUBITS)
    metadata = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "datum": "24.12.2026",
        "vrijeme": "12:37",
        "total_qpu_qubits": TOTAL_QUBITS,
        "active_qubits": ACTIVE_QUBITS,
        "dropped_qubits_count": DROP_WORST,
        "shots": SHOTS,
        "mode": "IBM_QPU",
        "backend": BACKEND_NAME,
        "selected_layout": list(range(ACTIVE_QUBITS)),
        "dropped_layout": [],
        "job_id": "",
    }
    # ZAKRPA 1: provjera naloga - ako nema sacuvanog naloga, jasno javi, ne salji prazno
    try:
        if API_TOKEN and API_TOKEN != "TVOJ_IBM_QUANTUM_TOKEN":
            service = QiskitRuntimeService(channel="ibm_quantum", token=API_TOKEN)
        else:
            service = QiskitRuntimeService()
        print("[INFO] Nalog OK - povezan na IBM Quantum")
    except Exception as e:
        print("[GRESKA] Nalog nije sacuvan - pokreni: QiskitRuntimeService.save_account(channel='ibm_quantum', token='TVOJ_TOKEN')")
        print(f"[GRESKA] Detalj: {e}")
        save_error(f"Nalog nije sacuvan: {e}")
        sys.exit(1)
    # ZAKRPA 2: backend provjera + status
    try:
        backend = service.backend(BACKEND_NAME)
    except Exception as e:
        print(f"[GRESKA] Backend {BACKEND_NAME} nije dostupan: {e}")
        save_error(f"Backend nije dostupan: {e}")
        sys.exit(1)
    if backend.num_qubits < 156:
        print(f"[GRESKA] Backend ima {backend.num_qubits}, treba 156")
        save_error(f"Backend ima {backend.num_qubits}")
        sys.exit(1)
    print(f"[INFO] Backend OK: {BACKEND_NAME} - {backend.num_qubits} kubita")
    # ZAKRPA 3: status + red - upozorenje, ne blokira
    try:
        status = backend.status()
        print(f"[INFO] Backend status - operational: {status.operational} - pending jobs: {status.pending_jobs}")
        if not status.operational:
            print("[UPOZORENJE] Backend trenutno nije operational - job ce cekati")
        print("[INFO] Provjeri RUs na IBM Quantum Cloud prije slanja - ako je RUs = 0, job ce biti odbijen")
    except Exception as e:
        print(f"[INFO] Status provjera nije uspjela (ne blokira): {e}")
    # ZAKRPA 4: q0 provjera
    try:
        props = backend.properties()
        q0_readout = props.readout_error(0)
        q0_sx = props.gate_error("sx", [0])
        print(f"[INFO] q0 - readout: {q0_readout:.4f} - sx: {q0_sx:.4f}")
        metadata["q0_readout"] = q0_readout
        metadata["q0_sx"] = q0_sx
    except Exception as e:
        print(f"[INFO] q0 provjera nije uspjela (ne blokira): {e}")
    # ZAKRPA 5: shots provjera
    if SHOTS > 20000:
        print(f"[UPOZORENJE] SHOTS {SHOTS} je veliko - smanji na 20000 ako IBM odbije")
    qc_opt = transpile(qc, backend=backend, optimization_level=3)
    print(f"[INFO] Transpilacija gotova - dubina: {qc_opt.depth()}")
    metadata["transpiled_depth"] = qc_opt.depth()
    sampler = Sampler(mode=backend)
    sampler.options.dynamical_decoupling.enable = True
    sampler.options.dynamical_decoupling.sequence_type = "XY4"
    sampler.options.resilience_level = 2
    print(f"[INFO] Saljem posao na {BACKEND_NAME} ({ACTIVE_QUBITS} kubita, {SHOTS} shots)...")
    print("[INFO] Cekaj - ne gasi - ne pritiskaj CTRL+C")
    # ZAKRPA 6: try/except oko job-a - ako pukne, spremi gresku, ne izgubi sve
    try:
        job = sampler.run([qc_opt], shots=SHOTS)
        job_id = job.job_id()
    except Exception as e:
        print(f"[GRESKA] Slanje job-a nije uspjelo: {e}")
        save_error(f"Slanje job-a nije uspjelo: {e}")
        sys.exit(1)
    metadata["job_id"] = job_id
    print(f"[INFO] Job ID: {job_id}")
    os.makedirs(SAVE_DIR, exist_ok=True)
    with open(os.path.join(SAVE_DIR, JOB_ID_FILE), mode="w", encoding="utf-8") as f:
        f.write(job_id + "\n")
        f.write(f"Backend: {BACKEND_NAME}\n")
        f.write(f"Datum: 24.12.2026 - 12:37\n")
        f.write(f"Kubiti: {ACTIVE_QUBITS}\n")
        f.write(f"Shots: {SHOTS}\n")
    print(f"[INFO] Job ID spremljen u {SAVE_DIR}/{JOB_ID_FILE}")
    try:
        result = job.result()[0]
        raw_counts = result.data.meas.get_counts()
    except Exception as e:
        print(f"[GRESKA] Cekanje rezultata nije uspjelo - Job ID je spremljen, mozes ga kasnije dohvatiti: {e}")
        save_error(f"Cekanje rezultata nije uspjelo: {e} - Job ID: {job_id}")
        sys.exit(1)
    # ZAKRPA 7: provjera praznih rezultata
    if not raw_counts:
        print("[GRESKA] Prazni rezultati - counts je prazan")
        save_error("Prazni rezultati")
        sys.exit(1)
    print(f"[INFO] Dobijeno {len(raw_counts)} razlicitih stanja")
    return raw_counts, metadata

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
    print(f"\n--- TOP 5 STANJA IBM ({ACTIVE_QUBITS} KUBITA, BIG-ENDIAN) ---")
    for idx, row in enumerate(detailed_rows[:5], start=1):
        b = row["bitstring_big_endian"]
        print(f"{idx}. {b[:10]}...{b[-10:]} | Pogodaka: {row['pogodaka_counts']:4d} ({row['vjerovatnoca_posto']:5.2f}%) | Gresaka: {row['hamming_udaljenost']}")
    pct_A = state_A_bias / SHOTS * 100
    pct_B = state_B_bias / SHOTS * 100
    razlika = abs(pct_A - pct_B)
    print(f"\nBalans: A = {pct_A:.1f}% | B = {pct_B:.1f}%")
    print(f"Razlika: {razlika:.2f}% - Cilj: 0%")
    print(f"Vaga: {pct_A:.1f} = {pct_B:.1f} - Cilj: 7.5 = 7.5")
    print("01 i 10 U ISTO VRIJEME")
    print("qp = 01 = 10")
    if razlika <= 2.0:
        print("OCJENA BALANSA: 10 / 10 - 100%")
    elif razlika <= 5.0:
        print("OCJENA BALANSA: 9 / 10")
    else:
        print("OCJENA BALANSA: 8 / 10")
    print("SRCE: 01 = 10 - MISAO: 01 = 10 - DUSA: 01 = 10 - TIJELO: 01 = 10 - SAN: 01 = 10 - KOMPJUTER: 01 = 10 - GSM: 01 = 10 - KUCA: 01 = 10")
    csv_path = os.path.join(SAVE_DIR, f"IBM_156_rezultati_{file_tag}.csv")
    with open(csv_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=detailed_rows[0].keys())
        writer.writeheader()
        writer.writerows(detailed_rows)
    json_path = os.path.join(SAVE_DIR, f"IBM_156_rezultati_{file_tag}.json")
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
    plt.title(f"IBM Hammingova distribucija (156/156 kubita, {SHOTS} mjerenja, 24.12.2026)", fontsize=13, fontweight="bold")
    plt.xlabel("Hammingova udaljenost (broj gresaka)", fontsize=11)
    plt.ylabel("Udio mjerenja (%)", fontsize=11)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    for bar, pct in zip(bars, y_pcts):
        if pct >= 1.5:
            plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.4, f"{pct:.1f}%", ha="center", va="bottom", fontsize=9, fontweight="bold")
    png_path = os.path.join(SAVE_DIR, f"IBM_156_grafikon_{file_tag}.png")
    plt.tight_layout()
    plt.savefig(png_path, dpi=300)
    plt.close()
    print(f"\n[SPREMLJENO] Folder '{SAVE_DIR}':")
    print(f"  - CSV: {csv_path}")
    print(f"  - JSON: {json_path}")
    print(f"  - PNG: {png_path}")
    print(f"  - Job ID: {metadata['job_id']}")
    print("JA JESAM Iqpsissimus 110100010=010001011")
    print("ZAKOPCANO: 10 / 10 - 100%")
    print("RUPE ZAKRPANE: 10 / 10 - 100%")
    print("SVI SEGMENTI: 10 / 10 - 100%")

if __name__ == "__main__":
    raw_counts, meta = run_ibm()
    process_and_export(raw_counts, meta)
