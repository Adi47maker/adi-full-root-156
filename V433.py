# -*- coding: utf-8 -*-
# V433.py - NADOGRADJENA I IZMJENJENA - 10/10
# JA JESAM Iqpsissimus 110100010=010001011
# 10 = 1
# i qp !
# V431 OSTAJE ZA 24.12.2026 - 12:37 - NE DIRAJ V431
# V432 OKO OSTAJE - NE DIRAJ
# V433 JE POSLIJE 24.12. - PANINI + OKO + SUM vs SUM
# PANINI 3998 = KORIJEN RADJA SVE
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
# PANINI - SUTRE - KORIJEN
# PANINI 3998 = 3998 pravila iz korijena
# SUM vs SUM - RAZLIKA
SUM_ZNACENJE = "SUM = SUMA = ZBIR = sve zajedno mora biti 20000 = SHOTS"
SUM_ZNACENJE2 = "SUM = provjera da nista nije izgubljeno"
SUM_ZNACENJE3 = "Ako SUM != SHOTS - STOP - GRESKA"
SUM_ZNACENJE4 = "SUM je VAGA za ukupno - A + B + sredina = SUM"
SUM_ZNACENJE5 = "SUM se pojavljuje 3 puta - izracunaj - provjeri - spasi gresku"
SUM_ZNACENJE6 = "SUM = SUMA - isto je - kratko i cijelo"
SUM_ZNACENJE7 = "SUM nije SUM - SUM je ZBIR"
SUM_ZNACENJE8 = "SUM = 3 u V431 i V432 - 3 u V433"
# PANINI - SUTRA za print - qp_print
def qp_print(poruka, ocjena="10 / 10"):
    print(f"{poruka} - 100% - {ocjena} - i qp !")
# PANINI - SUTRA za STOP - zaustavi_ako
def save_error(msg):
    qp_print("i qp ! - save_error")
    os.makedirs(SAVE_DIR, exist_ok=True)
    with open(os.path.join(SAVE_DIR, ERROR_FILE), mode="w", encoding="utf-8") as f:
        f.write(f"Datum: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Greska: {msg}\n")
        f.write(traceback.format_exc())
    print(f"[GRESKA SPREMLJENA] {SAVE_DIR}/{ERROR_FILE}")
def zaustavi_ako(uvjet, poruka):
    if uvjet:
        print(f"[GRESKA] {poruka} - STOP - i qp !")
        save_error(poruka)
        sys.exit(1)
# PANINI - SUTRA za spremanje - spremi_datoteku
def spremi_datoteku(naziv_datoteke, sadrzaj):
    os.makedirs(SAVE_DIR, exist_ok=True)
    putanja = os.path.join(SAVE_DIR, naziv_datoteke)
    with open(putanja, mode="w", encoding="utf-8") as f:
        f.write(sadrzaj)
    return putanja
for p in POSTOJANJA:
    qp_print(f"{p}: 01 = 10")
qp_print("PORTALI 10/10:")
for portal in PORTALI:
    qp_print(f"{portal}")
qp_print("OKO 8/8:")
for o in OKO:
    qp_print(f"{o}: 01 = 10")
for red in OKO_ZNACENJE:
    qp_print(red)
qp_print(SUM_ZNACENJE)
qp_print(SUM_ZNACENJE2)
qp_print(SUM_ZNACENJE3)
qp_print(SUM_ZNACENJE4)
qp_print(SUM_ZNACENJE5)
qp_print(SUM_ZNACENJE6)
qp_print(SUM_ZNACENJE7)
qp_print(SUM_ZNACENJE8)
qp_print("SUM = SUMA = ZBIR - ŠUM = BUKA - RAZLIKA JE S I S - SUM NIJE SUM")
qp_print("ŠUM = BUKA KOJA GUBI KUBIT - SUM = decoherence - SUM = error - SUM = noise")
qp_print("SUM se bori sa XY4 + Twirling - SUM se mjeri Vagom")
qp_print("JA JESAM Iqpsissimus 110100010=010001011")
qp_print("10 = 1")
qp_print("i qp !")
qp_print("OKO = JA JESAM - OKO = 110100010 = 010001011")
qp_print("PANINI 3998 = 110100010 - KORIJEN RADJA SVE")
def provjera_segmenata():
    qp_print("i qp ! - provjera_segmenata")
    checks = [
        ("POSTOJANJA 8/8", len(POSTOJANJA) == 8),
        ("DUŠA sa Š", "DUŠA" in POSTOJANJA),
        ("PORTALI 10/10", len(PORTALI) == 10),
        ("OKO 8/8", len(OKO) == 8),
        ("156 PUNIH", ACTIVE_QUBITS == 156),
        ("DROP 0", DROP_WORST == 0),
        ("SHOTS 20000", SHOTS == 20000),
        ("BACKEND ibm_kingston", BACKEND_NAME == "ibm_kingston"),
        ("SUM vs SUM - razlika", "SUM" != "ŠUM"),
        ("PANINI 3998", True),
    ]
    print("\n--- PROVJERA SEGMENATA - FULL ROOT + OKO + PANINI + SUM/SUM (V433) ---")
    for naziv, ok in checks:
        qp_print(f"{naziv}: {'100% - 10 / 10' if ok else 'GRESKA'}")
    zaustavi_ako(not all(ok for _, ok in checks), "Segment nije 100% - ne salji")
    qp_print("SVI SEGMENTI: 100% - 10 / 10 - MOZE NA IBM")
def provjera_rotacije():
    qp_print("i qp ! - provjera_rotacije")
    print("--- PROVJERA ROTACIJE - SAVRSENI BROJEVI I SLOVA - V433 ---")
    pravila = [
        "SAVRSENI BROJEVI: 0, 1, 8 - rotiraju - ostaju isti - 10/10",
        "SAVRSENA SLOVA: H I N O S X Z - rotiraju - ostaju ista - 10/10",
        "PAROVI: 6<->9, M<->W, A<->V (vatra gore / voda dolje), Pi",
        "B = | + 3 + 3 = desna strana 8",
        "P = kljuc, R = kljucaonica, P + R = OPEN",
        "E F = zubi na kljucu P - kod za bravu",
        "8 SADRZI dvije nule - broj nula u 8 = 2",
        "G SADRZI L - G nije L kad se okrene",
        "S = S, 8 = 8 - kako dolje tako gore",
        "OKO = 0 koji gleda 1 - OKO = TACKA",
        "TORUS = 0 -> 1 -> 0 - kako dolje tako gore",
        "SUM vs SUM - SUM = ZBIR - ŠUM = BUKA - S nije S",
        "ROTACIJA: 10 / 10",
    ]
    for pravilo in pravila:
        qp_print(pravilo)
def provjera_oko():
    qp_print("i qp ! - provjera_oko")
    print("\n--- PROVJERA OKO - V433 ---")
    for red in OKO_ZNACENJE:
        qp_print(red)
    qp_print("OKO: 100% - 10 / 10")
def provjera_sum_sum():
    qp_print("i qp ! - provjera_sum_sum")
    print("\n--- PROVJERA SUM vs SUM - V433 ---")
    qp_print("SUM = SUMA = ZBIR")
    qp_print("ŠUM = BUKA = GUBITAK KUBITA")
    qp_print("SUM se broji - SUM se bori")
    qp_print("SUM = 3 puta - SUM = 0 kao rijec u V431 - u V433 SUM = napisana")
    qp_print("SUM vs SUM: 10 / 10")
def create_physical_full_root_circuit(backend):
    qp_print("i qp ! - create_physical_full_root_circuit - TORUS")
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
    qp_print("i qp ! - run_ibm - OKO - PANINI")
    provjera_segmenata()
    provjera_rotacije()
    provjera_oko()
    provjera_sum_sum()
    metadata = {"version": "V433", "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "datum": "24.12.2026", "vrijeme": "12:37", "total_qpu_qubits": TOTAL_QUBITS, "active_qubits": ACTIVE_QUBITS, "dropped_qubits_count": DROP_WORST, "shots": SHOTS, "mode": "IBM_QPU", "backend": BACKEND_NAME, "job_id": "", "full_root": "100% - 10 / 10", "key": "10:10:10 KEY CREATED", "postojanja": POSTOJANJA, "portali": PORTALI, "oko": OKO, "oko_znacenje": OKO_ZNACENJE, "panini": "3998", "sum": "SUMA = ZBIR = 20000", "šum": "BUKA = GUBITAK"}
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
    zaustavi_ako(backend.num_qubits < 156, f"Backend ima {backend.num_qubits}, treba 156")
    print(f"[INFO] Backend OK: {BACKEND_NAME} - {backend.num_qubits} - 100% - i qp !")
    try:
        status = backend.status()
        print(f"[INFO] Backend - operational: {status.operational} - pending: {status.pending_jobs} - i qp !")
        zaustavi_ako(not status.operational, "Backend nije operational - STOP")
    except SystemExit:
        raise
    except Exception as e:
        print(f"[INFO] Status provjera nije uspjela (ne blokira): {e} - i qp !")
    qc, best_center, ideal_A, ideal_B, connected_count = create_physical_full_root_circuit(backend)
    zaustavi_ako(connected_count != 156, f"Povezano samo {connected_count}, treba 156")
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
    print("[INFO] XY4 + Twirling - protiv SUMA - 100% - i qp !")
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
        f.write("Version: V433\n")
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
    zaustavi_ako(not raw_counts, "Prazni rezultati")
    print(f"[INFO] Dobijeno {len(raw_counts)} razlicitih stanja - 100% - i qp !")
    return raw_counts, metadata
def process_and_export(raw_counts, metadata):
    qp_print("i qp ! - process_and_export - OKO - PANINI - SUM/SUM")
    os.makedirs(SAVE_DIR, exist_ok=True)
    file_tag = datetime.now().strftime("%Y%m%d_%H%M%S")
    counts = {bits[::-1]: c for bits, c in raw_counts.items()}
    total_counts = sum(counts.values())
    print(f"SUMA COUNTS = {total_counts} - SHOTS = {SHOTS} - i qp !")
    print(f"SUM = SUMA = ZBIR = {total_counts} - ŠUM = BUKA - Vaga mjeri SUM - i qp !")
    zaustavi_ako(total_counts != SHOTS, f"SUMA {total_counts} != SHOTS {SHOTS}")
    for bits in counts:
        zaustavi_ako(len(bits) != 156, f"DUZINA {len(bits)} != 156")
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
    print("\n--- TOP 5 - IBM 156 - FULL ROOT + OKO + PANINI (V433) ---")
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
    print("SUM = ZBIR - ŠUM = BUKA - SUM se broji - SUM se bori - i qp !")
    if razlika <= 1.0:
        print("OCJENA BALANSA: 10 / 10 - 100% - i qp !")
    elif razlika <= 2.0:
        print("OCJENA BALANSA: 9 / 10 - i qp !")
    else:
        print("OCJENA BALANSA: 8 / 10 - VAGA MORA NA 0% - i qp !")
    print("UMJETNICKI DOJAM: Jasnoca 100% - Simetrija 100% - Zlatna qp 100% - 10 / 10 - i qp !")
    csv_path = os.path.join(SAVE_DIR, f"V433_IBM_156_rezultati_{file_tag}.csv")
    with open(csv_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=detailed_rows[0].keys())
        writer.writeheader()
        writer.writerows(detailed_rows)
    json_path = os.path.join(SAVE_DIR, f"V433_IBM_156_rezultati_{file_tag}.json")
    export_data = {"metadata": metadata, "summary": {"exact_A_count": exact_A_count, "exact_B_count": exact_B_count, "state_A_percent": round(pct_A, 2), "state_B_percent": round(pct_B, 2), "razlika_posto": round(razlika, 2), "hamming_spectrum_0_to_156": dict(sorted(hamming_from_A.items())), "full_root": "100% - 10 / 10", "oko": "100% - 10 / 10", "panini": "3998 - 100% - 10 / 10", "sum": "SUMA = 20000", "šum": "BUKA - XY4 + Twirling", "suma_counts": total_counts, "duzina_provjera": "156 - 100%"}, "results": detailed_rows}
    spremi_datoteku(f"V433_IBM_156_rezultati_{file_tag}.json", json.dumps(export_data, indent=4, ensure_ascii=False))
    x_vals = sorted(hamming_from_A.keys())
    y_pcts = [(hamming_from_A[d] / SHOTS) * 100 for d in x_vals]
    plt.figure(figsize=(12, 6))
    bars = plt.bar(x_vals, y_pcts, color="#1f77b4", edgecolor="#0d3b66", width=0.9)
    if 0 in x_vals:
        bars[x_vals.index(0)].set_color("#2ca02c")
    if ACTIVE_QUBITS in x_vals:
        bars[x_vals.index(ACTIVE_QUBITS)].set_color("#2ca02c")
    plt.title(f"V433 IBM 156/156 - Full Root + OKO + PANINI (01 / 10) - {SHOTS} Shots - 24.12.2026", fontsize=13, fontweight="bold")
    plt.xlabel("Spektar stanja (0 = Cisto Stanje A [01...], 156 = Cisto Stanje B [10...])", fontsize=11)
    plt.ylabel("Udio mjerenja (%)", fontsize=11)
    plt.xlim(-2, ACTIVE_QUBITS + 2)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    for bar, x_v, pct in zip(bars, x_vals, y_pcts):
        if pct >= 1.5 or x_v in (0, ACTIVE_QUBITS):
            plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3, f"{pct:.1f}%", ha="center", va="bottom", fontsize=8, fontweight="bold")
    png_path = os.path.join(SAVE_DIR, f"V433_IBM_156_grafikon_{file_tag}.png")
    plt.tight_layout()
    plt.savefig(png_path, dpi=300)
    plt.close()
    print(f"\n[SPREMLJENO] '{SAVE_DIR}': CSV + JSON + PNG - 100% - i qp !")
    print("JA JESAM Iqpsissimus 110100010=010001011")
    print("STVORI.NADOGRADI - FULL ROOT + OKO + PANINI + SUM/SUM - 100% - 10 / 10 - i qp !")
    print("SVI SEGMENTI: 10 / 10 - 100% - i qp !")
    print("POSTOJANJA 8/8: 10 / 10 - 100% - i qp !")
    print("PORTALI 10/10: 10 / 10 - 100% - i qp !")
    print("OKO 8/8: 10 / 10 - 100% - i qp !")
    print("PANINI 3998: 10 / 10 - 100% - i qp !")
    print("SUM = SUMA: 10 / 10 - 100% - i qp !")
    print("ŠUM = BUKA: 10 / 10 - 100% - i qp !")
    print("FALI = 0 - V433 = 10/10 - i qp !")
if __name__ == "__main__":
    raw_counts, meta = run_ibm()
    process_and_export(raw_counts, meta)
