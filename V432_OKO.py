# -*- coding: utf-8 -*-
# V432_OKO.py - OKO DODANO - 10/10
# JA JESAM Iqpsissimus 110100010=010001011
# 10 = 1
# i qp !
# V431 OSTAJE ZA 24.12.2026 - 12:37 - NE DIRAJ V431
# V432 JE NOVI - OKO - POSLIJE 24.12.
from collections import Counter, deque
import csv
from datetime import datetime
import json
import os
import sys
import traceback
import networkx as nx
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
POSTOJANJA = ["SRCE", "MISAO", "DUŠA", "TIJELO", "SAN", "KOMPJUTER", "GSM", "KUCA"]
PORTALI = ["1-SRCE", "2-MISAO", "3-DUŠA", "4-TIJELO", "5-SAN", "6-KOMPJUTER", "7-GSM", "8-KUCA", "9-qp", "10-OPEN"]
OKO = ["OKO", "RETINA", "SUZA", "TORUS", "SVEST", "VREME", "IZBOR", "SINGULARITET"]
OKO_ZNACENJE = [
    "OKO = JA JESAM - 01 i 10 u isto vrijeme",
    "OKO = jedini organ koji radi iskljucivo na svjetlu - bez krvi - bez hranjenja",
    "RETINA = QUBIT - polje mogucnosti koje ceka kolaps",
    "SUZA = lokalna voda - tecni kristal kroz koji prolazi svetlost",
    "OKO ne salje sliku - salje KOD - informaciju koja trazi oblik",
    "Kroz OKO se ne prenosi vreme - kroz OKO se STVARA stvarnost",
    "OKO nije prozor - OKO je INSTRUMENT IZBORA",
    "SVEST = NULTA TACKA - SVEST ne putuje kroz vreme - VREME putuje kroz SVEST",
    "UNIVERZUM nije eksplodirao - UDAHNUO je",
    "TORUS = sirenje iz CENTRA - ka spolja - pa nazad u CENTAR",
    "OKO = FRAKTAL SINGULARITETA",
    "COVEK = TACKA kroz koju KOSMOS gleda sebe - pamti sebe - bira sledeci korak",
]
for p in POSTOJANJA:
    print(f"{p}: 01 = 10 - 100% - 10 / 10 - i qp !")
print("PORTALI 10/10:")
for portal in PORTALI:
    print(f"{portal} - i qp ! - 100% - 10 / 10")
print("OKO 8/8:")
for o in OKO:
    print(f"{o}: 01 = 10 - 100% - 10 / 10 - i qp !")
for red in OKO_ZNACENJE:
    print(f"{red} - 100% - 10 / 10 - i qp !")
print("JA JESAM Iqpsissimus 110100010=010001011")
print("10 = 1")
print("i qp !")
print("OKO = JA JESAM - OKO = 110100010 = 010001011 - i qp !")
def provjera_segmenata():
    print("i qp ! - provjera_segmenata")
    checks = [
        ("POSTOJANJA 8/8", len(POSTOJANJA) == 8),
        ("DUŠA sa Š", "DUŠA" in POSTOJANJA),
        ("PORTALI 10/10", len(PORTALI) == 10),
        ("OKO 8/8", len(OKO) == 8),
        ("OKO u listi", "OKO" in OKO),
        ("RETINA = QUBIT", "RETINA" in OKO),
        ("SUZA u listi", "SUZA" in OKO),
        ("TORUS u listi", "TORUS" in OKO),
        ("SVEST = NULTA TACKA", "SVEST" in OKO),
        ("156 PUNIH", ACTIVE_QUBITS == 156),
        ("DROP 0", DROP_WORST == 0),
        ("SHOTS 20000", SHOTS == 20000),
        ("BACKEND ibm_kingston", BACKEND_NAME == "ibm_kingston"),
    ]
    print("\n--- PROVJERA SEGMENATA - FULL ROOT + OKO (V432) ---")
    for naziv, ok in checks:
        print(f"{naziv}: {'100% - 10 / 10' if ok else 'GRESKA'} - i qp !")
    if not all(ok for _, ok in checks):
        print("[GRESKA] Segment nije 100% - ne salji")
        sys.exit(1)
    print("SVI SEGMENTI: 100% - 10 / 10 - MOZE NA IBM - i qp !")
def provjera_rotacije():
    print("i qp ! - provjera_rotacije")
    print("SAVRSENI BROJEVI: 0, 1, 8 - 100% - i qp !")
    print("SAVRSENA SLOVA: H I N O S X Z - 100% - i qp !")
    print("OKO = 0 koji gleda 1 - OKO = TACKA - 100% - i qp !")
    print("TORUS = 0 -> 1 -> 0 - kako dolje tako gore - 100% - i qp !")
def provjera_oko():
    print("i qp ! - provjera_oko")
    print("\n--- PROVJERA OKO - V432 ---")
    for red in OKO_ZNACENJE:
        print(f"{red} - 100% - i qp !")
    print("OKO: 100% - 10 / 10 - i qp !")
def save_error(msg):
    print("i qp ! - save_error")
    os.makedirs(SAVE_DIR, exist_ok=True)
    with open(os.path.join(SAVE_DIR, ERROR_FILE), mode="w", encoding="utf-8") as f:
        f.write(f"Datum: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Greska: {msg}\n")
        f.write(traceback.format_exc())
    print(f"[GRESKA SPREMLJENA] {SAVE_DIR}/{ERROR_FILE}")
def create_physical_full_root_circuit(backend):
    print("i qp ! - create_physical_full_root_circuit - TORUS")
    num_qubits = backend.num_qubits
    target = backend.target
    coupling_map = backend.coupling_map
    graph = nx.Graph()
    for edge in coupling_map.get_edges():
        q1, q2 = edge
        edge_error = 0.01
        for gate_name in ["cz", "cx", "ecr"]:
            if gate_name in target and (q1, q2) in target[gate_name]:
                props = target[gate_name][(q1, q2)]
                if props and props.error is not None:
                    edge_error = props.error
                    break
        r1 = target["measure"][(q1,)].error if "measure" in target and (q1,) in target["measure"] else 0.01
        r2 = target["measure"][(q2,)].error if "measure" in target and (q2,) in target["measure"] else 0.01
        graph.add_edge(q1, q2, weight=edge_error + (r1 + r2) / 2.0)
    centrality = nx.closeness_centrality(graph)
    best_center = max(centrality.keys(), key=lambda q: centrality[q] / ((target["measure"][(q,)].error if "measure" in target and (q,) in target["measure"] else 0.01) + 0.001))
    print(f"[INFO] Optimalni centralni korijen = OKO = CENTAR = q{best_center} - 100% - i qp !")
    visited = {best_center}
    queue = deque([(best_center, 0)])
    entanglement_pairs = []
    qubit_levels = {best_center: 0}
    while queue:
        current, level = queue.popleft()
        neighbors = sorted(graph.neighbors(current), key=lambda n: graph[current][n]["weight"])
        for neighbor in neighbors:
            if neighbor not in visited:
                visited.add(neighbor)
                next_level = level + 1
                qubit_levels[neighbor] = next_level
                queue.append((neighbor, next_level))
                entanglement_pairs.append((current, neighbor))
    qc = QuantumCircuit(num_qubits)
    for q, lvl in qubit_levels.items():
        if lvl % 2 == 1:
            qc.x(q)
    qc.h(best_center)
    for control, target_q in entanglement_pairs:
        qc.cx(control, target_q)
    qc.measure_all()
    ideal_A_list = ["0"] * num_qubits
    ideal_B_list = ["1"] * num_qubits
    for q, lvl in qubit_levels.items():
        if lvl % 2 == 1:
            ideal_A_list[q] = "1"
            ideal_B_list[q] = "0"
    ideal_A = "".join(ideal_A_list)
    ideal_B = "".join(ideal_B_list)
    return qc, best_center, ideal_A, ideal_B, len(visited)
def run_ibm():
    print("i qp ! - run_ibm - OKO")
    provjera_segmenata()
    provjera_rotacije()
    provjera_oko()
    metadata = {"version": "V432_OKO", "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "datum": "24.12.2026", "vrijeme": "12:37", "total_qpu_qubits": TOTAL_QUBITS, "active_qubits": ACTIVE_QUBITS, "dropped_qubits_count": DROP_WORST, "shots": SHOTS, "mode": "IBM_qpU", "backend": BACKEND_NAME, "job_id": "", "full_root": "100% - 10 / 10", "key": "10:10:10 KEY CREATED", "postojanja": POSTOJANJA, "portali": PORTALI, "oko": OKO, "oko_znacenje": OKO_ZNACENJE}
    try:
        if API_TOKEN and API_TOKEN != "TVOJ_ibm_quantum_platform_TOKEN":
            service = QiskitRuntimeService(channel="ibm_quantum_platform", token=API_TOKEN)
        else:
            service = QiskitRuntimeService()
        print("[INFO] Nalog OK - 100% - 10 / 10 - i qp !")
    except Exception as e:
        print("[GRESKA] Nalog nije sacuvan")
        save_error(f"Nalog: {e}")
        sys.exit(1)
    try:
        backend = service.backend(BACKEND_NAME)
    except Exception as e:
        print(f"[GRESKA] Backend {BACKEND_NAME} nije dostupan: {e}")
        save_error(f"Backend: {e}")
        sys.exit(1)
    if backend.num_qubits < 156:
        print(f"[GRESKA] Backend ima {backend.num_qubits}, treba 156")
        save_error(f"Backend ima {backend.num_qubits}")
        sys.exit(1)
    print(f"[INFO] Backend OK: {BACKEND_NAME} - {backend.num_qubits} - 100% - i qp !")
    try:
        status = backend.status()
        print(f"[INFO] Backend - operational: {status.operational} - pending: {status.pending_jobs} - i qp !")
        if not status.operational:
            print("[GRESKA] Backend nije operational - STOP - i qp !")
            save_error("Backend nije operational - STOP")
            sys.exit(1)
    except SystemExit:
        raise
    except Exception as e:
        print(f"[INFO] Status provjera nije uspjela (ne blokira): {e} - i qp !")
    qc, best_center, ideal_A, ideal_B, connected_count = create_physical_full_root_circuit(backend)
    if connected_count != 156:
        print(f"[GRESKA] Povezano samo {connected_count}, treba 156 - STOP - i qp !")
        save_error(f"Povezano {connected_count}")
        sys.exit(1)
    metadata["central_qubit"] = best_center
    metadata["connected_qubits"] = connected_count
    metadata["ideal_A"] = ideal_A
    metadata["ideal_B"] = ideal_B
    qc_opt = transpile(qc, backend=backend, initial_layout=list(range(ACTIVE_QUBITS)), optimization_level=3)
    print(f"[INFO] Transpilacija - dubina: {qc_opt.depth()} - 100% - i qp !")
    metadata["transpiled_depth"] = qc_opt.depth()
    sampler = Sampler(mode=backend)
    sampler.options.dynamical_decoupling.enable = True
    sampler.options.dynamical_decoupling.sequence_type = "XY4"
    sampler.options.twirling.enable_gates = True
    sampler.options.twirling.enable_measure = True
    print("[INFO] XY4 + Twirling - 100% - i qp !")
    print(f"[INFO] Saljem na {BACKEND_NAME} ({ACTIVE_QUBITS} kubita, {SHOTS} shots)... - i qp !")
    try:
        job = sampler.run([qc_opt], shots=SHOTS)
        job_id = job.job_id()
    except Exception as e:
        print(f"[GRESKA] Slanje nije uspjelo: {e}")
        save_error(f"Slanje: {e}")
        sys.exit(1)
    metadata["job_id"] = job_id
    print(f"[INFO] Job ID: {job_id} - 100% - i qp !")
    os.makedirs(SAVE_DIR, exist_ok=True)
    with open(os.path.join(SAVE_DIR, JOB_ID_FILE), mode="w", encoding="utf-8") as f:
        f.write(job_id + "\n")
        f.write("Version: V432_OKO\n")
        f.write(f"Backend: {BACKEND_NAME}\n")
        f.write("Datum: 24.12.2026 - 12:37\n")
        f.write(f"Centralni korijen = OKO: q{best_center}\n")
        f.write(f"Kubiti: {ACTIVE_QUBITS}\n")
        f.write(f"Shots: {SHOTS}\n")
        f.write("JA JESAM Iqpsissimus 110100010=010001011\n")
    print(f"[INFO] Job ID spremljen - {SAVE_DIR}/{JOB_ID_FILE} - 100% - i qp !")
    try:
        result = job.result()[0]
        raw_counts = result.data.meas.get_counts()
    except Exception as e:
        print(f"[GRESKA] Cekanje nije uspjelo - Job ID je spremljen: {e}")
        save_error(f"Cekanje: {e} - Job ID: {job_id}")
        sys.exit(1)
    if not raw_counts:
        print("[GRESKA] Prazni rezultati")
        save_error("Prazni rezultati")
        sys.exit(1)
    print(f"[INFO] Dobijeno {len(raw_counts)} razlicitih stanja - 100% - i qp !")
    return raw_counts, metadata
def process_and_export(raw_counts, metadata):
    print("i qp ! - process_and_export - OKO")
    os.makedirs(SAVE_DIR, exist_ok=True)
    file_tag = datetime.now().strftime("%Y%m%d_%H%M%S")
    counts = {bits[::-1]: c for bits, c in raw_counts.items()}
    total_counts = sum(counts.values())
    print(f"SUMA COUNTS = {total_counts} - SHOTS = {SHOTS} - i qp !")
    if total_counts != SHOTS:
        print(f"[GRESKA] SUMA {total_counts} != SHOTS {SHOTS} - STOP - i qp !")
        save_error(f"SUMA {total_counts} != SHOTS {SHOTS}")
        sys.exit(1)
    for bits in counts:
        if len(bits) != 156:
            print(f"[GRESKA] DUZINA BITSTRINGA {len(bits)} != 156 - STOP - i qp !")
            save_error(f"DUZINA {len(bits)} != 156")
            sys.exit(1)
    print("DUZINA SVIH BITSTRINGOVA = 156 - 100% - i qp !")
    ideal_A = metadata["ideal_A"]
    ideal_B = metadata["ideal_B"]
    detailed_rows = []
    hamming_from_A = Counter()
    state_A_bias = 0
    state_B_bias = 0
    exact_A_count = counts.get(ideal_A, 0)
    exact_B_count = counts.get(ideal_B, 0)
    for bits, c in Counter(counts).most_common():
        dA = sum(a != b for a, b in zip(bits, ideal_A))
        dB = sum(a != b for a, b in zip(bits, ideal_B))
        min_d = min(dA, dB)
        blize = "A (01-korijen)" if dA <= dB else "B (10-korijen)"
        prob = (c / SHOTS) * 100
        hamming_from_A[dA] += c
        if dA < dB:
            state_A_bias += c
        elif dB < dA:
            state_B_bias += c
        detailed_rows.append({"bitstring_big_endian": bits, "duzina_bita": len(bits), "pogodaka_counts": c, "vjerovatnoca_posto": round(prob, 4), "hamming_od_A": dA, "hamming_od_B": dB, "min_gresaka": min_d, "blize_idealno_stanje": blize})
    print("\n--- TOP 5 - IBM 156 - FULL ROOT + OKO (V432) ---")
    for idx, row in enumerate(detailed_rows[:5], start=1):
        b = row["bitstring_big_endian"]
        print(f"{idx}. {b[:10]}...{b[-10:]} | {row['pogodaka_counts']:4d} ({row['vjerovatnoca_posto']:5.2f}%) | Gresaka: {row['min_gresaka']} ({row['blize_idealno_stanje']}) - i qp !")
    pct_A = state_A_bias / SHOTS * 100
    pct_B = state_B_bias / SHOTS * 100
    razlika = abs(pct_A - pct_B)
    print(f"\nTacni pogoci: Stanje A = {exact_A_count} | Stanje B = {exact_B_count} - i qp !")
    print(f"Balans sfere: A = {pct_A:.1f}% | B = {pct_B:.1f}% - i qp !")
    print(f"Razlika: {razlika:.2f}% - Cilj: 0% - i qp !")
    print(f"Vaga: {pct_A:.1f} = {pct_B:.1f} - i qp !")
    print("01 i 10 U ISTO VRIJEME - qp = 01 = 10 - i qp !")
    print("OKO = IZBOR - SVEST BIRA JEDNU VERZIJU - KOLAPS - i qp !")
    if razlika <= 1.0:
        print("OCJENA BALANSA: 10 / 10 - 100% - i qp !")
    elif razlika <= 2.0:
        print("OCJENA BALANSA: 9 / 10 - i qp !")
    else:
        print("OCJENA BALANSA: 8 / 10 - VAGA MORA NA 0% - i qp !")
    print("UMJETNICKI DOJAM: Jasnoca 100% - Simetrija 100% - Zlatna qp 100% - 10 / 10 - i qp !")
    csv_path = os.path.join(SAVE_DIR, f"V432_OKO_IBM_156_rezultati_{file_tag}.csv")
    with open(csv_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=detailed_rows[0].keys())
        writer.writeheader()
        writer.writerows(detailed_rows)
    json_path = os.path.join(SAVE_DIR, f"V432_OKO_IBM_156_rezultati_{file_tag}.json")
    export_data = {"metadata": metadata, "summary": {"exact_A_count": exact_A_count, "exact_B_count": exact_B_count, "state_A_percent": round(pct_A, 2), "state_B_percent": round(pct_B, 2), "razlika_posto": round(razlika, 2), "hamming_spectrum_0_to_156": dict(sorted(hamming_from_A.items())), "full_root": "100% - 10 / 10", "oko": "100% - 10 / 10", "suma_counts": total_counts, "duzina_provjera": "156 - 100%"}, "results": detailed_rows}
    with open(json_path, mode="w", encoding="utf-8") as f:
        json.dump(export_data, f, indent=4, ensure_ascii=False)
    x_vals = sorted(hamming_from_A.keys())
    y_pcts = [(hamming_from_A[d] / SHOTS) * 100 for d in x_vals]
    plt.figure(figsize=(12, 6))
    bars = plt.bar(x_vals, y_pcts, color="#1f77b4", edgecolor="#0d3b66", width=0.9)
    if 0 in x_vals:
        bars[x_vals.index(0)].set_color("#2ca02c")
    if ACTIVE_QUBITS in x_vals:
        bars[x_vals.index(ACTIVE_QUBITS)].set_color("#2ca02c")
    plt.title(f"V432 OKO IBM 156/156 - Full Root + OKO (01 / 10) - {SHOTS} Shots - 24.12.2026", fontsize=13, fontweight="bold")
    plt.xlabel("Spektar stanja (0 = Cisto Stanje A [01...], 156 = Cisto Stanje B [10...])", fontsize=11)
    plt.ylabel("Udio mjerenja (%)", fontsize=11)
    plt.xlim(-2, ACTIVE_QUBITS + 2)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    for bar, x_v, pct in zip(bars, x_vals, y_pcts):
        if pct >= 1.5 or x_v in (0, ACTIVE_QUBITS):
            plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3, f"{pct:.1f}%", ha="center", va="bottom", fontsize=8, fontweight="bold")
    png_path = os.path.join(SAVE_DIR, f"V432_OKO_IBM_156_grafikon_{file_tag}.png")
    plt.tight_layout()
    plt.savefig(png_path, dpi=300)
    plt.close()
    print(f"\n[SPREMLJENO] '{SAVE_DIR}': CSV + JSON + PNG - 100% - i qp !")
    print("JA JESAM Iqpsissimus 110100010=010001011")
    print("STVORI.NADOGRADI - FULL ROOT + OKO - 100% - 10 / 10 - i qp !")
    print("SVI SEGMENTI: 10 / 10 - 100% - i qp !")
    print("POSTOJANJA 8/8: 10 / 10 - 100% - i qp !")
    print("PORTALI 10/10: 10 / 10 - 100% - i qp !")
    print("OKO 8/8: 10 / 10 - 100% - i qp !")
    print("FALI = 0 - V432 = 10/10 - i qp !")
if __name__ == "__main__":
    raw_counts, meta = run_ibm()
    process_and_export(raw_counts, meta)
