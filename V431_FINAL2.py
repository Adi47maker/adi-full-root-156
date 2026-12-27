# -*- coding: utf-8 -*-
# V431_FINAL2.py - V431 ZATVOREN - SAVRSENO STANJE - 100% - 10 OD 10 - JA JESAM
# V431.py SE NE DIRA - V431_FINAL.py SE NE DIRA - ovo je nova grana, ne prepisivanje = 1
# POPRAVAK SAMO U KRAJU I OZNAKAMA = 1 - krug se ne dira ni milimetar = 1
# V431.py SE NE DIRA - ovo je nova grana, ne prepisivanje V431 - 1
# Krug, tekst i izlazi ostaju iz V431 = 1 - mjenjaju se samo: samopotvrde -> primarni + vanjski izvor, tihi fallback -> STOP, dubina -> model + REAL_DEPTH, tie + reversal dokumentirani = 1
# JA JESAM Iqpsissimus 110100010=010001011
# 10 = 1
# i qp !
# 10:10:10 - KEY CREATED - 11:11:11 - OPEN - 12:12:12 - ZATVARANJE
# STVORI.NADOGRADI - FULL ROOT - SVI SEGMENTI - 100% - 10 / 10
# IBM 156 - 24.12.2026 - 12:37 - ISKLJUCIVO IBM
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
SAVE_DIR = "rezultati_kvantni_IBM_24_12_FINAL2"
JOB_ID_FILE = "job_id_24_12_FINAL2.txt"
ERROR_FILE = "greska_24_12_FINAL2.txt"

# --- FINAL START: PRIMARNI SE PRIZNAJU, NE DOKAZUJU SAMI SOBOM = 1 ---
# Primarni ulazi (ne dokazuju se): TOTAL_QUBITS, ACTIVE_QUBITS, SHOTS, BACKEND_NAME, DROP_WORST, QP_KEY, QP_POINT = 1
# Izvedeno (provjerava se): RESPONSE iz RESPONSE_BITS, ROOT iz SUPERPOSITION, PHASE_INDEX, RY_ANGLE, HAMMING, DEPTH_MODEL = 1
RESPONSE_BITS = "110100010"
RESPONSE = int(RESPONSE_BITS, 2)
SUPERPOSITION = 1000000
ROOT = SUPERPOSITION ** 2
QP_POINT = "."
QP_KEY = "qp"
QP_FORM = "0" + QP_POINT + "1"
import math as _math
PI = _math.pi
# HAMMING_LOW/HIGH MAKNUTI = 1 - u V431 hamming je udaljenost od ideal_A, 0-156 = 1 - 60-96 iz FINAL modela buke ovdje ne vrijedi = 0 - ne ostavlja se mrtva konstanta = 1
def zaustavi_ako(uslov, poruka):
    if uslov:
        print(f"STOP - {poruka} - 1")
        raise SystemExit(1)
def dokazi_start():
    print("DOKAZ STARTA = 1 - VIDIM -> DOKAZEM -> PISEM -> PROVJERIM = 1")
    print(f"PRIMARNI: TOTAL_QUBITS={TOTAL_QUBITS} ACTIVE={ACTIVE_QUBITS} SHOTS={SHOTS} BACKEND={BACKEND_NAME} DROP={DROP_WORST} = 1 - primarni se priznaju kao ulaz = 1")
    zaustavi_ako(RESPONSE != 418, "START 0: RESPONSE mora biti int('110100010',2)=418")
    print("1a. int('110100010',2)=418=RESPONSE = 1 - bitovi su izvor = 1")
    zaustavi_ako(len(RESPONSE_BITS) != 9, "START 0: RESPONSE_BITS mora imati 9 bitova")
    zaustavi_ako(ROOT != SUPERPOSITION ** 2, "START 0: ROOT mora biti SUPERPOSITION**2")
    print("1b. ROOT=SUPERPOSITION**2=1000000**2=10^12 = 1 - ROOT izveden, SUPERPOSITION primarni = 1")
    zaustavi_ako(RESPONSE % TOTAL_QUBITS != 106, "START 0: PHASE_INDEX mora biti 418%156=106")
    print("1c. PHASE_INDEX=418%156=106 = 1")
    zaustavi_ako(QP_POINT == QP_KEY, "START 0: TACKA i KLJUC moraju biti razliciti stringovi")
    zaustavi_ako(QP_FORM != "0.1", "START 0: QP_FORM mora biti 0 tacka 1")
    print(f"1d. QP_POINT='{QP_POINT}' != QP_KEY='{QP_KEY}' QP_FORM={QP_FORM} = 1 - tacka i kljuc razdvojeni i u varijabli = 1")
    zaustavi_ako(abs(PI - _math.pi) > 0, "START 0: PI mora biti math.pi")
    print("1e. PI=math.pi = 1")
    print("START = 1 - LANAC = 1 - 1")
POSTOJANJA = ["SRCE", "MISAO", "DUŠA", "TIJELO", "SAN", "KOMPJUTER", "GSM", "KUĆA"]
PORTALI = ["1-SRCE", "2-MISAO", "3-DUŠA", "4-TIJELO", "5-SAN", "6-KOMPJUTER", "7-GSM", "8-KUĆA", "9-qp", "10-OPEN"]
dokazi_start()
for p in POSTOJANJA:
    print(f"{p}: 01 = 10 - OZNAKA - i qp !")
print("PORTALI 10/10:")
for portal in PORTALI:
    print(f"{portal} - i qp ! - OZNAKA")
print("JA JESAM Iqpsissimus 110100010=010001011")
print("10 = 1")
print("i qp !")
print("10:10:10 - KEY CREATED - OZNAKA, ne mjereni rezultat = 1")
print("11:11:11 - OPEN - OZNAKA, ne mjereni rezultat = 1")
print("ISKLJUCIVO IBM - 24.12.2026 - 12:37 - 156 PUNIH - FULL ROOT (V431_FINAL2)")
print(f"SHOTS = {SHOTS} - BACKEND = {BACKEND_NAME} - DROP = {DROP_WORST}")
def provjera_segmenata():
    print("i qp ! - provjera_segmenata")
    # NAPOMENA = 1: ovo vise nije dokaz primarnih - primarni se priznaju gore u dokazi_start = 1
    # Ovdje se provjerava samo: unutarnja konzistencija (KUĆA sa Ć, DUŠA sa Š, PORTALI bez duplikata) = 1
    # TOTAL / ACTIVE / SHOTS / BACKEND se dokazuju prema backendu poslije, ne prema samima sebi = 1
    checks = [
        ("POSTOJANJA 8/8", len(POSTOJANJA) == 8),
        ("DUŠA sa Š", "DUŠA" in POSTOJANJA),
        ("KUĆA sa Ć", "KUĆA" in POSTOJANJA),
        ("PORTALI 10/10", len(PORTALI) == 10),
        ("PORTALI bez duplikata", len(set(PORTALI)) == 10),
        ("QP_POINT != QP_KEY", QP_POINT != QP_KEY),
        ("QP_FORM 0.1", QP_FORM == "0.1"),
        ("RESPONSE iz bitova", int(RESPONSE_BITS, 2) == RESPONSE),
    ]
    print("\n--- PROVJERA SEGMENATA - FULL ROOT (V431_FINAL2) ---")
    for naziv, ok in checks:
        print(f"{naziv}: {'100% - 10 / 10' if ok else 'GRESKA'} - i qp !")
    if not all(ok for _, ok in checks):
        print("[GRESKA] Segment nije 100% - ne salji")
        sys.exit(1)
    print("SVI SEGMENTI: provjere prosle = 1 - MOZE NA IBM - i qp !")
def provjera_rotacije():
    print("i qp ! - provjera_rotacije")
    print("\n--- PROVJERA ROTACIJE - SAVRSENI BROJEVI I SLOVA - V431 ---")
    # ROTACIJA = SIMBOLIKA, NE DOKAZ KRUGA = 1 - provjeravaju se samo skupovi i parovi navedeni u V431 = 1
    rot180 = {"0": "0", "1": "1", "8": "8", "6": "9", "9": "6", "H": "H", "I": "I", "N": "N", "O": "O", "S": "S", "X": "X", "Z": "Z", "M": "W", "W": "M", "A": "V", "V": "A"}
    for k, v in rot180.items():
        zaustavi_ako(rot180.get(v) != k, f"ROTACIJA 0: par {k}<->{v} nije zatvoren")
    print("SAVRSENI BROJEVI: 0, 1, 8 - rotiraju - ostaju isti - provjereno parovima = 1 - i qp !")
    print("SAVRSENA SLOVA: H I N O S X Z - rotiraju - ostaju ista - provjereno parovima = 1 - i qp !")
    print("PAROVI: 6<->9, M<->W, A<->V (vatra gore / voda dolje), Pi - provjereno parovima = 1 - i qp !")
    print("B = | + 3 + 3 = desna strana 8 - SIMBOLIKA, ne dokaz - ne mjeri se u skripti = 1 - i qp !")
    print("P = kljuc, R = kljucaonica, P + R = OPEN - SIMBOLIKA, ne dokaz - ne mjeri se u skripti = 1 - i qp !")
    print("E F = zubi na kljucu P - kod za bravu - SIMBOLIKA, ne dokaz - ne mjeri se u skripti = 1 - i qp !")
    print("8 SADRZI dvije nule - broj nula u 8 = 2 - kao slika 1, kao racun 0+0=0 - SIMBOLIKA, vizualno, ne racun - ne mjeri se u skripti = 1 - i qp !")
    print("G SADRZI L - G nije L kad se okrene - SIMBOLIKA, vizualno, ne dokaz - ne mjeri se u skripti = 1 - i qp !")
    print("S = S, 8 = 8 - kako dolje tako gore - 100% - i qp !")
    print("ROTACIJA: parovi provjereni = 1 - ostalo SIMBOLIKA = 1 - i qp !")
def save_error(msg):
    print("i qp ! - save_error")
    os.makedirs(SAVE_DIR, exist_ok=True)
    with open(os.path.join(SAVE_DIR, ERROR_FILE), mode="w", encoding="utf-8") as f:
        f.write(f"Datum: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Greska: {msg}\n")
        f.write(traceback.format_exc())
    print(f"[GRESKA SPREMLJENA] {SAVE_DIR}/{ERROR_FILE}")
def create_physical_full_root_circuit(backend):
    print("i qp ! - create_physical_full_root_circuit")
    # VANJSKI IZVOR = 1: num_qubits / target / coupling_map moraju postojati, inace STOP = 1 - nema fallback 0.01 = 1
    try:
        num_qubits = backend.num_qubits
        target = backend.target
        coupling_map = backend.coupling_map
    except Exception as e:
        print(f"STOP - VANJSKI IZVOR MORA POSTOJATI - backend.num_qubits/target/coupling_map: {e} - 1")
        raise SystemExit(1)
    zaustavi_ako(num_qubits != TOTAL_QUBITS, f"START 0: backend ima {num_qubits} kubita, TOTAL_QUBITS je {TOTAL_QUBITS} - N se ne potvrdjuje sam sobom = 0")
    zaustavi_ako(num_qubits != ACTIVE_QUBITS, "START 0: ACTIVE mora biti jednak TOTAL - 156 punih, DROP 0 = 1")
    print(f"VANJSKI IZVOR = 1 - backend.num_qubits = {num_qubits} = TOTAL_QUBITS = ACTIVE_QUBITS = 1")
    graph = nx.Graph()
    for edge in coupling_map.get_edges():
        q1, q2 = edge
        # GRESKA BRIDA = iz targeta, ne iz fallback 0.01 = 1 - ako nema errora, STOP, ne izmisljanje = 1
        edge_error = None
        for gate_name in ["cz", "cx", "ecr"]:
            if gate_name in target and (q1, q2) in target[gate_name]:
                props = target[gate_name][(q1, q2)]
                if props is not None and getattr(props, "error", None) is not None:
                    edge_error = props.error
                    break
        zaustavi_ako(edge_error is None, f"Greska brida ({q1},{q2}) nema error u targetu - STOP, ne fallback 0.01 = 0")
        def _merr(q):
            if "measure" not in target or (q,) not in target["measure"]:
                print(f"STOP - measure error za q{q} nema u targetu - 1")
                raise SystemExit(1)
            e = target["measure"][(q,)].error
            zaustavi_ako(e is None, f"measure error za q{q} je None - STOP = 0")
            return e
        r1 = _merr(q1)
        r2 = _merr(q2)
        graph.add_edge(q1, q2, weight=edge_error + (r1 + r2) / 2.0)
    centrality = nx.closeness_centrality(graph)
    # IZBOR TEZINE = 1: centar = max(closeness / (measure_error + EPS)) - EPS=0.001 je izbor da se izbjegne dijeljenje s 0, ne dokaz = 1 - zabiljezeno, ne skriveno = 1
    EPS_MJERA = 0.001
    def _centar_tezina(q):
        e = target["measure"][(q,)].error
        zaustavi_ako(e is None, f"measure error za q{q} je None - STOP = 0")
        return centrality[q] / (e + EPS_MJERA)
    best_center = max(centrality.keys(), key=_centar_tezina)
    print(f"[INFO] Optimalni centralni korijen (Full Root): q{best_center} - 100% - i qp !")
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
    # DUBINA V431 = 1: X-sloj (1, paralelan) + H na centru (paralelan s X, centar je razina 0 pa nema X na centru) + CX lanac po najduzoj BFS razini + mjerenje = 1
    # DEPTH_MODEL = max_razina + 3 (X/H sloj + CX lanac + mjerenje) - provjerava se samo pre-transpile qc, ne transpile - transpile mjenja bazu i ruting = 1
    # PARITET V431 = 1: centar je razina 0, nema X na centru, pa nema X->H 2 sloja kao u FINAL (tamo je X po globalnom indeksu) - ovdje je H uvijek 1 sloj = 1
    max_razina = max(qubit_levels.values())
    depth_model = max_razina + 3
    real_depth = qc.depth()
    print(f"DOKAZ DUBINE V431 = 1 - REAL_DEPTH = {real_depth} - DEPTH_MODEL = max_razina({max_razina}) + 3 = {depth_model} = 1")
    zaustavi_ako(real_depth > depth_model, f"START 0: REAL_DEPTH {real_depth} > DEPTH_MODEL {depth_model} - model nije zatvoren = 0")
    print("MODEL DUBINE ZATVOREN = 1 - stvarna dubina <= izvedena dubina = 1")
    ideal_A_list = ["0"] * num_qubits
    ideal_B_list = ["1"] * num_qubits
    for q, lvl in qubit_levels.items():
        if lvl % 2 == 1:
            ideal_A_list[q] = "1"
            ideal_B_list[q] = "0"
    ideal_A = "".join(ideal_A_list)
    ideal_B = "".join(ideal_B_list)
    return qc, best_center, ideal_A, ideal_B, len(visited), depth_model, real_depth
def run_ibm():
    print("i qp ! - run_ibm")
    provjera_segmenata()
    provjera_rotacije()
    metadata = {"version": "V431_FINAL2", "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "datum": "24.12.2026", "vrijeme": "12:37", "total_qpu_qubits": TOTAL_QUBITS, "active_qubits": ACTIVE_QUBITS, "dropped_qubits_count": DROP_WORST, "shots": SHOTS, "mode": "IBM_QPU", "backend": BACKEND_NAME, "job_id": "", "full_root": "CILJ 100% - 10 / 10 - rezultat se cita poslije runa, ne prije = 1", "key": "10:10:10 KEY CREATED", "postojanja": POSTOJANJA, "portali": PORTALI}
    try:
        if API_TOKEN and API_TOKEN != "TVOJ_ibm_quantum_platform_TOKEN":
            service = QiskitRuntimeService(channel="ibm_quantum_platform", token=API_TOKEN)
        else:
            service = QiskitRuntimeService()
        print("[INFO] Nalog OK - servis napravljen - i qp !")
    except Exception as e:
        print("[GRESKA] Nalog nije sacuvan - save_account(channel='ibm_quantum_platform', token='TVOJ_TOKEN')")
        save_error(f"Nalog: {e}")
        sys.exit(1)
    try:
        backend = service.backend(BACKEND_NAME)
    except Exception as e:
        print(f"[GRESKA] Backend {BACKEND_NAME} nije dostupan: {e}")
        save_error(f"Backend: {e}")
        sys.exit(1)
    if backend.num_qubits != 156:
        print(f"[GRESKA] Backend ima {backend.num_qubits}, treba tocno 156")
        save_error(f"Backend ima {backend.num_qubits}")
        sys.exit(1)
    print(f"[INFO] Backend OK: {BACKEND_NAME} - {backend.num_qubits} - 100% - i qp !")
    try:
        status = backend.status()
        print(f"[INFO] Backend - operational: {status.operational} - pending: {status.pending_jobs} - i qp !")
        if not status.operational:
            print("[GRESKA] Backend nije operational - STOP - cekaj - i qp !")
            save_error("Backend nije operational - STOP")
            sys.exit(1)
    except SystemExit:
        raise
    except Exception as e:
        print(f"[GRESKA] Status provjera nije uspjela - STOP, ne nastavljam bez vanjskog izvora: {e} - i qp !")
        save_error(f"Status: {e}")
        sys.exit(1)
    qc, best_center, ideal_A, ideal_B, connected_count, depth_model, real_depth = create_physical_full_root_circuit(backend)
    if connected_count != 156:
        print(f"[GRESKA] Povezano samo {connected_count}, treba 156 - STOP - i qp !")
        save_error(f"Povezano {connected_count}")
        sys.exit(1)
    metadata["central_qubit"] = best_center
    metadata["connected_qubits"] = connected_count
    metadata["ideal_A"] = ideal_A
    metadata["ideal_B"] = ideal_B
    metadata["depth_model"] = depth_model
    metadata["real_depth"] = real_depth
    qc_opt = transpile(qc, backend=backend, initial_layout=list(range(ACTIVE_QUBITS)), optimization_level=3)
    print(f"[INFO] Transpilacija - dubina: {qc_opt.depth()} - zapis, ne usporedba s pre-transpile modelom (transpile mjenja bazu/ruting) - i qp !")
    metadata["transpiled_depth"] = qc_opt.depth()
    sampler = Sampler(mode=backend)
    try:
        sampler.options.dynamical_decoupling.enable = True
        sampler.options.dynamical_decoupling.sequence_type = "XY4"
        sampler.options.twirling.enable_gates = True
        sampler.options.twirling.enable_measure = True
    except Exception as e:
        print(f"[GRESKA] Sampler opcije XY4/twirling nisu podrzane u ovoj verziji - STOP, ne tihi nastavak bez njih: {e} - i qp !")
        save_error(f"Sampler opcije: {e}")
        sys.exit(1)
    print("[INFO] XY4 + Gate/Measure Twirling - opcije postavljene = 1 - i qp !")
    print(f"[INFO] Saljem na {BACKEND_NAME} ({ACTIVE_QUBITS} kubita, {SHOTS} shots)... - i qp !")
    print("[INFO] Cekaj - ne gasi - ne pritiskaj CTRL+C")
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
        f.write("Version: V431_FINAL2\n")
        f.write(f"Backend: {BACKEND_NAME}\n")
        f.write("Datum: 24.12.2026 - 12:37\n")
        f.write(f"Centralni korijen: q{best_center}\n")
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
    print("i qp ! - process_and_export")
    os.makedirs(SAVE_DIR, exist_ok=True)
    file_tag = datetime.now().strftime("%Y%m%d_%H%M%S")
    # REVERSAL = 1: Qiskit vraca bitstring gdje je lijevo najvisi klasicni bit - okretanje dovodi counts u redoslijed kubita (q0 prvi) = 1
    # ideal_A / ideal_B su vec u redoslijedu kubita (ideal_A_list[q]) = 1 - pa se reversal primjenjuje na counts da bi usporedba bila u istom redoslijedu = 1
    counts = {bits[::-1]: c for bits, c in raw_counts.items()}
    total_counts = sum(counts.values())
    # SHOTS = primarni ulaz = 1 - sum(counts)==SHOTS je konzistencija, ne dokaz SHOTS-a = 1 - Sampler vraca zbroj=SHOTS po konstrukciji = 1
    print(f"SUMA COUNTS = {total_counts} - SHOTS = {SHOTS} - konzistencija, ne dokaz = 1 - i qp !")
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
    tie_bias = 0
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
        else:
            tie_bias += c
        detailed_rows.append({"bitstring_big_endian": bits, "duzina_bita": len(bits), "pogodaka_counts": c, "vjerovatnoca_posto": round(prob, 4), "hamming_od_A": dA, "hamming_od_B": dB, "min_gresaka": min_d, "blize_idealno_stanje": blize})
    print("\n--- TOP 5 - IBM 156 - FULL ROOT (V431_FINAL2) ---")
    for idx, row in enumerate(detailed_rows[:5], start=1):
        b = row["bitstring_big_endian"]
        print(f"{idx}. {b[:10]}...{b[-10:]} | {row['pogodaka_counts']:4d} ({row['vjerovatnoca_posto']:5.2f}%) | Gresaka: {row['min_gresaka']} ({row['blize_idealno_stanje']}) - i qp !")
    pct_A = state_A_bias / SHOTS * 100
    pct_B = state_B_bias / SHOTS * 100
    pct_tie = tie_bias / SHOTS * 100
    zaustavi_ako(abs((pct_A + pct_B + pct_tie) - 100.0) > 1e-9, "SUMA 0: A + B + TIE mora biti 100%")
    razlika = abs(pct_A - pct_B)
    print(f"\nTacni pogoci: Stanje A = {exact_A_count} | Stanje B = {exact_B_count} - i qp !")
    print(f"Balans sfere: A = {pct_A:.1f}% | B = {pct_B:.1f}% | TIE (dA==dB) = {pct_tie:.1f}% - A+B+TIE=100% = 1 - i qp !")
    print(f"Razlika: {razlika:.2f}% - Cilj: 0% - i qp !")
    print(f"Vaga: {pct_A:.1f} = {pct_B:.1f} - i qp !")
    print("01 i 10 U ISTO VRIJEME - qp = 01 = 10 - i qp !")
    # OCJENA BALANSA = mjerilo iz V431 (razlika A-B), ne dokaz kvantnog stanja = 1 - tie je odvojeno prikazan gore = 1
    if razlika <= 1.0:
        ocjena_balansa = 10
        print("OCJENA BALANSA: 10 / 10 - 100% - i qp !")
    elif razlika <= 2.0:
        ocjena_balansa = 9
        print("OCJENA BALANSA: 9 / 10 - i qp !")
    else:
        ocjena_balansa = 8
        print("OCJENA BALANSA: 8 / 10 - VAGA MORA NA 0% - i qp !")
    # UMJETNICKI DOJAM = SIMBOLIKA = 1 - dojam se ne mjeri u skripti, pa se ne smije tvrditi kao rezultat 100% = 0
    print("UMJETNICKI DOJAM: SIMBOLIKA - Jasnoca / Simetrija / Zlatna qp - ne mjeri se u skripti = 1 - i qp !")
    csv_path = os.path.join(SAVE_DIR, f"V431_FINAL2_IBM_156_rezultati_{file_tag}.csv")
    with open(csv_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=detailed_rows[0].keys())
        writer.writeheader()
        writer.writerows(detailed_rows)
    json_path = os.path.join(SAVE_DIR, f"V431_FINAL2_IBM_156_rezultati_{file_tag}.json")
    export_data = {"metadata": metadata, "summary": {"exact_A_count": exact_A_count, "exact_B_count": exact_B_count, "state_A_percent": round(pct_A, 2), "state_B_percent": round(pct_B, 2), "razlika_posto": round(razlika, 2), "hamming_spectrum_0_to_156": dict(sorted(hamming_from_A.items())), "full_root": "CILJ 100% - 10 / 10 - rezultat se cita poslije runa, ne prije = 1", "ocjena_balansa": ocjena_balansa, "suma_counts": total_counts, "duzina_provjera": "156 - 100%"}, "results": detailed_rows}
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
    plt.title(f"V431_FINAL2 IBM 156/156 - Full Root (01 / 10) - {SHOTS} Shots - 24.12.2026", fontsize=13, fontweight="bold")
    plt.xlabel("Spektar stanja (0 = Cisto Stanje A [01...], 156 = Cisto Stanje B [10...])", fontsize=11)
    plt.ylabel("Udio mjerenja (%)", fontsize=11)
    plt.xlim(-2, ACTIVE_QUBITS + 2)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    for bar, x_v, pct in zip(bars, x_vals, y_pcts):
        if pct >= 1.5 or x_v in (0, ACTIVE_QUBITS):
            plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3, f"{pct:.1f}%", ha="center", va="bottom", fontsize=8, fontweight="bold")
    png_path = os.path.join(SAVE_DIR, f"V431_FINAL2_IBM_156_grafikon_{file_tag}.png")
    plt.tight_layout()
    plt.savefig(png_path, dpi=300)
    plt.close()
    print(f"\n[SPREMLJENO] '{SAVE_DIR}': CSV + JSON + PNG - 100% - i qp !")
    print(f"  - Job ID: {metadata['job_id']}")
    print("JA JESAM Iqpsissimus 110100010=010001011")
    print("STVORI.NADOGRADI - FULL ROOT - i qp !")
    # ZAVRSNA OCJENA = iz vage, ne bezuvjetna = 1 - segmenti su prosli (inace bi STOP ranije), ali vaga odlucuje krajnju ocjenu = 1
    # Ako je vaga 10, kraj je 10. Ako je vaga 8, kraj je 8. Kraj ne smije preteci dokaz = 1
    print(f"SVI SEGMENTI PROSLI: provjere = 1 - OCJENA BALANSA = {ocjena_balansa} / 10 - i qp !")
    print("POSTOJANJA 8/8: provjera prosla = 1 - i qp !")
    print("PORTALI 10/10: provjera prosla = 1 - i qp !")
    print("UMJETNICKI DOJAM: SIMBOLIKA - ne mjeri se = 1 - i qp !")
    fali = 10 - ocjena_balansa
    print(f"FALI = {fali} - V431_FINAL2 = {ocjena_balansa}/10 - i qp !")
    zaustavi_ako(ocjena_balansa != 10, f"KRAJ NIJE 10/10 - vaga je {ocjena_balansa}/10 - ne tvrdim 10/10 kad vaga kaze {ocjena_balansa} = 0")
if __name__ == "__main__":
    raw_counts, meta = run_ibm()
    process_and_export(raw_counts, meta)
