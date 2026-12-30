# -*- coding: utf-8 -*-
# V434_FINAL_IBM156.py - FULL ROOT + OKO + PANINI + SUM/ŠUM + NAOPAKO - 10/10
# JA JESAM Iqpsissimus 110100010=010001011 | ADI = 110100010 | 10°=1 | i qp !
# V431 OSTAJE ZA 24.12.2026 - 12:37 - NE DIRAJ V431
# V432 OSTAJE - NE DIRAJ
# V433 OSTAJE - NE DIRAJ - OVO JE ISPRAVLJENA VERZIJA ZA PREGLED
#
# ISPRAVKE U ODNOSU NA V433:
# 1. Rotacija: A -> ∀, V -> Λ (ne A<->V)
# 2. Krug proizvodi ideal: H centar + CX BFS stablo = svi jednaki,
#    zatim X na neparnim razinama = 0101... / 1010... po razinama stabla
# 3. Measure error: prvo provjera None, pa tek citanje .error
# 4. Zadnji red: if __name__ == "__main__":
# 5. Ocjena balansa: razlika >10% vise ne daje 8/10
# 6. SUM_BUKA ostaje SUM_BUKA (šum), uz bliska stanja odvojeno u ispisu
# 7. ADI u bitstringu: ispisan i slucajni ocekivani postotak za usporedbu

from collections import Counter, deque
import csv
from datetime import datetime
import json
import math
import os
import sys
import traceback
import networkx as nx
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler

API_TOKEN = ""
BACKEND_NAME = "ibm_kingston"
TOTAL_QUBITS = 156
DROP_WORST = 0
ACTIVE_QUBITS = 156
SHOTS = 20000

SAVE_DIR = "rezultati_kvantni_IBM_V434_FINAL"
JOB_ID_FILE = "job_id_V434_FINAL.txt"
ERROR_FILE = "greska_V434_FINAL.txt"

ADI_CODE = "110100010"
RESPONSE_BITS = "110100010"
RESPONSE = int(RESPONSE_BITS, 2)  # 418
SUPERPOSITION = 1000000
ROOT = SUPERPOSITION ** 2  # 10^12
STEPEN_OZNAKA = "10°=1"
qp_POINT = "."
qp_KEY = "qp"
qp_FORM = "0" + qp_POINT + "1"
PI = math.pi

POSTOJANJA = ["SRCE", "MISAO", "DUŠA", "TIJELO", "SAN", "KOMPJUTER", "GSM", "KUĆA"]
PORTALI = ["1-SRCE", "2-MISAO", "3-DUŠA", "4-TIJELO", "5-SAN", "6-KOMPJUTER", "7-GSM", "8-KUĆA", "9-qp", "10-OPEN"]
OKO = ["OKO", "ROŽNJAČA", "RETINA", "SUZA", "TORUS", "SVJETLO", "VID", "SVIJEST"]
OKO_SUZA = "slana voda"
ROZNJACA_BEZ_KRVI = 1
OKO_ZNACENJE = [
    "1. OKO = organ vida - instrument izbora (01 i 10 u isto vrijeme)",
    "2. ROŽNJAČA = jedina bez krvi - prima svjetlo direktno",
    "3. RETINA = mrežnica - polje mogucnosti koje ceka kolaps",
    "4. SUZA = slana voda - tecni kristal kroz koji prolazi svjetlost",
    "5. ZJENICA = otvor za svjetlo",
    "6. SOČIVO = fokus",
    "7. STAKLASTO TIJELO = prozirno punjenje",
    "8. TORUS = polje oko oka - sirenje iz centra ka spolja i nazad",
    "9. SVJETLO = jedini ulaz oka",
    "10. VID = slika u mozgu - kod koji trazi oblik",
    "11. SVIJEST = nulta tacka - promatrac",
    "12. OKO = qp - centar promatranja (ADI = 110100010)",
]
PANINI_SUTRE = 3998
SUM_ZNACENJE = "SUMA = ZBIR = 20000"
SUM_BUKA_ZNACENJE = "ŠUM = DECOHERENCE / NOISE"

NAOPAKO_TRANSFORMACIJE = {
    "00_izvorno": "NAOPAKO",
    "01_horizontalno": "OꓘAꟼOAƝ",
    "10_vertikalno": "Ɲ∀Oᑭ∀ꓘO",
    "11_rotacija_180": "Oꓘ∀ᑭO∀N",
    "potpis": "Iqpsissimus",
    "oznaka": STEPEN_OZNAKA,
    "adi": ADI_CODE,
}


def qp_print(poruka, ocjena="10 / 10"):
    print(f"{qp_KEY}: {poruka} - {ocjena} - i qp !")


def save_error(msg):
    os.makedirs(SAVE_DIR, exist_ok=True)
    with open(os.path.join(SAVE_DIR, ERROR_FILE), mode="w", encoding="utf-8") as f:
        f.write(f"Datum: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Greska: {msg}\n")
        f.write(traceback.format_exc())
    print(f"[GRESKA SPREMLJENA] {SAVE_DIR}/{ERROR_FILE}")


def zaustavi_ako(uvjet, poruka):
    if uvjet:
        print(f"[STOP] {poruka} - i qp !")
        save_error(poruka)
        sys.exit(1)


def spremi_datoteku(naziv_datoteke, sadrzaj):
    os.makedirs(SAVE_DIR, exist_ok=True)
    putanja = os.path.join(SAVE_DIR, naziv_datoteke)
    with open(putanja, mode="w", encoding="utf-8") as f:
        f.write(sadrzaj)
    return putanja


def dokazi_start():
    print("--- DOKAZ STARTA V434_FINAL (VIDIM -> DOKAZEM -> PISEM -> PROVJERIM) ---")
    zaustavi_ako(RESPONSE != 418, "START 0: RESPONSE mora biti int('110100010', 2) = 418")
    zaustavi_ako(len(RESPONSE_BITS) != 9, "START 0: RESPONSE_BITS mora imati 9 bitova")
    zaustavi_ako(ADI_CODE != RESPONSE_BITS, "START 0: ADI_CODE mora odgovarati RESPONSE_BITS")
    zaustavi_ako(ROOT != SUPERPOSITION ** 2, "START 0: ROOT mora biti SUPERPOSITION ** 2")
    zaustavi_ako(RESPONSE % TOTAL_QUBITS != 106, "START 0: PHASE_INDEX mora biti 418 % 156 = 106")
    zaustavi_ako(qp_POINT == qp_KEY, "START 0: qp_POINT i qp_KEY moraju biti razliciti")
    zaustavi_ako(qp_FORM != "0.1", "START 0: qp_FORM mora biti 0.1")
    zaustavi_ako(abs(PI - math.pi) > 0, "START 0: PI mora biti math.pi")
    qp_print(f"START DOKAZAN: ADI={ADI_CODE} | RESPONSE={RESPONSE} | ROOT={ROOT} | {STEPEN_OZNAKA}")


def provjera_segmenata():
    checks = [
        ("POSTOJANJA 8/8", len(POSTOJANJA) == 8),
        ("DUŠA sa Š", "DUŠA" in POSTOJANJA),
        ("KUĆA sa Ć", "KUĆA" in POSTOJANJA),
        ("PORTALI 10/10", len(PORTALI) == 10 and len(set(PORTALI)) == 10),
        ("OKO 8/8", len(OKO) == 8 and ROZNJACA_BEZ_KRVI == 1 and OKO_SUZA == "slana voda"),
        ("OKO_ZNACENJE 12/12", len(OKO_ZNACENJE) == 12),
        ("PANINI 3998", PANINI_SUTRE == 3998),
        ("SUM != ŠUM", SUM_ZNACENJE != SUM_BUKA_ZNACENJE),
        ("156 PUNIH (DROP 0)", ACTIVE_QUBITS == 156 and DROP_WORST == 0),
        ("SHOTS 20000", SHOTS == 20000),
        ("BACKEND ibm_kingston", BACKEND_NAME == "ibm_kingston"),
        ("NAOPAKO 4 stanja", len(NAOPAKO_TRANSFORMACIJE["00_izvorno"]) == 7),
    ]
    print("\n--- PROVJERA SEGMENATA V434_FINAL ---")
    for naziv, ok in checks:
        qp_print(f"{naziv}: {'OK' if ok else 'GRESKA'}")
    zaustavi_ako(not all(ok for _, ok in checks), "Segment nije prosao provjeru - STOP")


def provjera_rotacije():
    print("\n--- PROVJERA ROTACIJE, SIMETRIJE I NAOPAKO (V434_FINAL) ---")
    # Rotacija 180: slovo ostaje isto, prelazi u par, ili prelazi u svoj okrenuti oblik
    rot180 = {
        "0": "0", "1": "1", "8": "8", "6": "9", "9": "6",
        "H": "H", "I": "I", "N": "N", "O": "O", "S": "S", "X": "X", "Z": "Z",
        "M": "W", "W": "M",
        "A": "∀", "∀": "A",   # A ima crtu, V je nema - A nije V
        "V": "Λ", "Λ": "V",
        "q": "b", "b": "q",   # qp rotirano = db, jedan znak, ne razdvaja se
        "p": "d", "d": "p",
    }
    for k, v in rot180.items():
        zaustavi_ako(rot180.get(v) != k, f"ROTACIJA: par {k}<->{v} nije zatvoren")

    qp_print("SAVRSENI BROJEVI: 0, 1, 8 - rotiraju - ostaju isti")
    qp_print("SAVRSENA SLOVA: H I N O S X Z - rotiraju - ostaju ista")
    qp_print("PAROVI: 6<->9, M<->W, A<->∀, V<->Λ, qp <-> db")
    qp_print(f"00 NAOPAKO            : {NAOPAKO_TRANSFORMACIJE['00_izvorno']}")
    qp_print(f"01 NAOPAKO            : {NAOPAKO_TRANSFORMACIJE['01_horizontalno']}")
    qp_print(f"10 NAOPAKO            : {NAOPAKO_TRANSFORMACIJE['10_vertikalno']}")
    qp_print(f"11 NAOPAKO            : {NAOPAKO_TRANSFORMACIJE['11_rotacija_180']}")
    qp_print(f"POTPIS I OZNAKA       : {NAOPAKO_TRANSFORMACIJE['potpis']} | {STEPEN_OZNAKA} | ADI = {ADI_CODE}")


def create_physical_full_root_circuit(backend):
    qp_print("Gradim fizicki BFS Full Root krug (BackendV2)")
    num_qubits = backend.num_qubits
    target = backend.target
    coupling_map = backend.coupling_map

    zaustavi_ako(num_qubits != TOTAL_QUBITS, f"Backend ima {num_qubits} kubita, treba {TOTAL_QUBITS}")
    zaustavi_ako("measure" not in target, "Nedostaje measure u targetu")

    def measure_error(q):
        props = target["measure"].get((q,))
        zaustavi_ako(props is None or props.error is None, f"Measure error je None za q{q}")
        return props.error

    graph = nx.Graph()
    for q1, q2 in coupling_map.get_edges():
        edge_error = None
        for gate_name in ["cz", "cx", "ecr"]:
            if gate_name in target and (q1, q2) in target[gate_name]:
                props = target[gate_name][(q1, q2)]
                if props is not None and getattr(props, "error", None) is not None:
                    edge_error = props.error
                    break
        zaustavi_ako(edge_error is None, f"Nedostaje greska brida ({q1},{q2}) u targetu")
        graph.add_edge(q1, q2, weight=edge_error + (measure_error(q1) + measure_error(q2)) / 2.0)

    centrality = nx.closeness_centrality(graph)
    eps_mjera = 0.001
    best_center = max(
        centrality.keys(),
        key=lambda q: centrality[q] / (measure_error(q) + eps_mjera)
    )
    qp_print(f"Optimalni centralni korijen = OKO = q{best_center}")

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

    zaustavi_ako(len(visited) != ACTIVE_QUBITS, f"Povezano samo {len(visited)} od {ACTIVE_QUBITS} kubita")
    zaustavi_ako(len(entanglement_pairs) != ACTIVE_QUBITS - 1, "BFS stablo mora imati 155 bridova")

    # ISPRAVKA: redoslijed kapija sada proizvodi ideal koji se mjeri.
    # 1) H na centru + CX po stablu = GHZ, svi kubiti jednaki (000... + 111...)
    # 2) X na neparnim razinama NAKON sprezanja = 0101... + 1010...
    qc = QuantumCircuit(num_qubits)
    qc.h(best_center)
    for control, target_q in entanglement_pairs:
        qc.cx(control, target_q)
    for q, lvl in qubit_levels.items():
        if lvl % 2 == 1:
            qc.x(q)
    qc.measure_all()

    max_razina = max(qubit_levels.values())
    depth_model = max_razina + 3  # H + CX stablo (max_razina) + X sloj + mjerenje
    real_depth = qc.depth()
    zaustavi_ako(real_depth > depth_model, f"Pre-transpile dubina {real_depth} > model {depth_model}")
    qp_print(f"Pre-transpile dubina zatvorena: REAL_DEPTH={real_depth} <= DEPTH_MODEL={depth_model}")

    ideal_A_list = ["0"] * num_qubits
    ideal_B_list = ["1"] * num_qubits
    for q, lvl in qubit_levels.items():
        if lvl % 2 == 1:
            ideal_A_list[q] = "1"
            ideal_B_list[q] = "0"
    ideal_A = "".join(ideal_A_list)
    ideal_B = "".join(ideal_B_list)
    # Vaga: oba ideala moraju imati jednak broj nula i jedinica ako razine to daju,
    # inace se ispisuje stvarni omjer, ne pretpostavlja se 78/78
    qp_print(f"IDEAL A: nule={ideal_A.count('0')} jedinice={ideal_A.count('1')}")
    qp_print(f"IDEAL B: nule={ideal_B.count('0')} jedinice={ideal_B.count('1')}")

    return qc, best_center, ideal_A, ideal_B, depth_model, real_depth


def run_ibm():
    dokazi_start()
    provjera_segmenata()
    provjera_rotacije()

    metadata = {
        "version": "V434_FINAL_IBM156",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "backend": BACKEND_NAME,
        "total_qubits": TOTAL_QUBITS,
        "active_qubits": ACTIVE_QUBITS,
        "drop_worst": DROP_WORST,
        "shots": SHOTS,
        "adi_code": ADI_CODE,
        "response": RESPONSE,
        "root": ROOT,
        "stepen_oznaka": STEPEN_OZNAKA,
        "naopako": NAOPAKO_TRANSFORMACIJE,
        "postojanja": POSTOJANJA,
        "portali": PORTALI,
        "oko": OKO,
        "oko_znacenje": OKO_ZNACENJE,
        "panini_sutre": PANINI_SUTRE,
        "sum_opis": SUM_ZNACENJE,
        "šum_opis": SUM_BUKA_ZNACENJE,
    }
    try:
        if API_TOKEN and API_TOKEN != "PASTE_TOKEN_HERE":
            service = QiskitRuntimeService(channel="ibm_quantum_platform", token=API_TOKEN)
        else:
            service = QiskitRuntimeService(channel="ibm_quantum_platform")
        qp_print("IBM Quantum Platform nalog OK")
    except Exception as e:
        save_error(f"Nalog: {e}")
        print(f"[GRESKA] Nalog nije ucitan: {e}")
        sys.exit(1)
    try:
        backend = service.backend(BACKEND_NAME)
        zaustavi_ako("sim" in backend.name.lower(), "Zabranjen simulator - samo stvarni hardver")
        status = backend.status()
        qp_print(f"Backend {backend.name} OK | operational={status.operational} | pending={status.pending_jobs}")
        zaustavi_ako(not status.operational, "Backend nije operational - STOP")
    except SystemExit:
        raise
    except Exception as e:
        save_error(f"Backend/Status: {e}")
        print(f"[GRESKA] Backend provjera nije uspjela: {e}")
        sys.exit(1)

    qc, best_center, ideal_A, ideal_B, depth_model, real_depth = create_physical_full_root_circuit(backend)
    metadata.update({
        "central_qubit": best_center,
        "ideal_A": ideal_A,
        "ideal_B": ideal_B,
        "depth_model": depth_model,
        "real_depth": real_depth,
    })
    qc_opt = transpile(qc, backend=backend, initial_layout=list(range(ACTIVE_QUBITS)), optimization_level=3)
    isa_depth = qc_opt.depth()
    metadata["transpiled_isa_depth"] = isa_depth
    qp_print(f"ISA transpilirana dubina: {isa_depth}")
    zaustavi_ako(isa_depth > 250, f"ISA dubina {isa_depth} prevelika za BFS stablo - STOP")

    sampler = Sampler(mode=backend)
    try:
        sampler.options.dynamical_decoupling.enable = True
        sampler.options.dynamical_decoupling.sequence_type = "XY4"
        sampler.options.twirling.enable_gates = True
        sampler.options.twirling.enable_measure = True
        qp_print("XY4 + Gate/Measure Twirling aktivirani")
    except Exception as e:
        save_error(f"Sampler opcije: {e}")
        print(f"[GRESKA] Sampler opcije nisu podrzane: {e}")
        sys.exit(1)

    qp_print(f"Saljem posao na {BACKEND_NAME} ({ACTIVE_QUBITS} kubita, {SHOTS} shots)...")
    try:
        job = sampler.run([qc_opt], shots=SHOTS)
        job_id = job.job_id()
    except Exception as e:
        save_error(f"Slanje: {e}")
        print(f"[GRESKA] Slanje nije uspjelo: {e}")
        sys.exit(1)
    metadata["job_id"] = job_id
    qp_print(f"Job ID: {job_id}")
    spremi_datoteku(
        JOB_ID_FILE,
        f"{job_id}\nVersion: V434_FINAL_IBM156\nBackend: {BACKEND_NAME}\n"
        f"Centralni korijen: q{best_center}\nKubiti: {ACTIVE_QUBITS}\nShots: {SHOTS}\n"
        f"ADI: {ADI_CODE} | {STEPEN_OZNAKA} | Iqpsissimus\n"
    )
    try:
        result = job.result()[0]
        raw_counts = result.data.meas.get_counts()
    except Exception as e:
        save_error(f"Cekanje rezultata (Job ID: {job_id}): {e}")
        print(f"[GRESKA] Cekanje rezultata nije uspjelo (Job ID spremljen): {e}")
        sys.exit(1)
    zaustavi_ako(not raw_counts, "Prazni rezultati s hardvera")
    return raw_counts, metadata


def process_and_export(raw_counts, metadata):
    os.makedirs(SAVE_DIR, exist_ok=True)
    file_tag = datetime.now().strftime("%Y%m%d_%H%M%S")
    counts = {bits[::-1]: c for bits, c in raw_counts.items()}
    total_counts = sum(counts.values())
    zaustavi_ako(total_counts != SHOTS, f"SUMA {total_counts} != SHOTS {SHOTS}")
    for bits in counts:
        zaustavi_ako(len(bits) != ACTIVE_QUBITS, f"Duzina bitstringa {len(bits)} != {ACTIVE_QUBITS}")

    ideal_A = metadata["ideal_A"]
    ideal_B = metadata["ideal_B"]
    detailed_rows = []
    hamming_from_A = Counter()
    state_A_bias = state_B_bias = tie_bias = 0
    adi_match_count = 0
    bliska_stanja = 0  # min Hamming <= 5, blizu ideala ali ne egzaktno
    exact_A_count = counts.get(ideal_A, 0)
    exact_B_count = counts.get(ideal_B, 0)

    for bits, c in Counter(counts).most_common():
        dA = sum(a != b for a, b in zip(bits, ideal_A))
        dB = sum(a != b for a, b in zip(bits, ideal_B))
        min_d = min(dA, dB)
        blize = "A (01-korijen)" if dA < dB else ("B (10-korijen)" if dB < dA else "TIE (sredina)")
        hamming_from_A[dA] += c
        if dA < dB:
            state_A_bias += c
        elif dB < dA:
            state_B_bias += c
        else:
            tie_bias += c
        if 0 < min_d <= 5:
            bliska_stanja += c
        if ADI_CODE in bits:
            adi_match_count += c
        detailed_rows.append({
            "bitstring_q0_to_q155": bits,
            "duzina_bita": len(bits),
            "pogodaka_counts": c,
            "vjerovatnoca_posto": round(c / SHOTS * 100, 4),
            "hamming_od_A": dA,
            "hamming_od_B": dB,
            "min_gresaka": min_d,
            "blize_idealno_stanje": blize,
        })

    pct_A = state_A_bias / SHOTS * 100
    pct_B = state_B_bias / SHOTS * 100
    pct_tie = tie_bias / SHOTS * 100
    razlika = abs(pct_A - pct_B)
    sum_zbroj_egzaktni = exact_A_count + exact_B_count
    sum_odstupanje = SHOTS - sum_zbroj_egzaktni

    # ISPRAVKA: vaga važe, velika razlika vise ne daje 8/10
    if razlika <= 1.0:
        ocjena_balansa = 10
    elif razlika <= 2.0:
        ocjena_balansa = 9
    elif razlika <= 5.0:
        ocjena_balansa = 7
    elif razlika <= 10.0:
        ocjena_balansa = 5
    elif razlika <= 25.0:
        ocjena_balansa = 3
    else:
        ocjena_balansa = 1

    # Slucajna prisutnost ADI niza u 156 bitova, za usporedbu, ne kao dokaz
    pozicije = ACTIVE_QUBITS - len(ADI_CODE) + 1
    adi_slucajno_posto = (1 - (1 - 1 / 2 ** len(ADI_CODE)) ** pozicije) * 100

    print("\n--- REZULTATI V434_FINAL_IBM156 ---")
    print(f"Tacni pogoci: Stanje A = {exact_A_count} | Stanje B = {exact_B_count}")
    print(f"Balans sfere: A = {pct_A:.2f}% | B = {pct_B:.2f}% | TIE = {pct_tie:.2f}% | Razlika = {razlika:.2f}%")
    print(f"SUM_ZBROJ (egzaktni A+B) = {sum_zbroj_egzaktni} | ODSTUPANJE = {sum_odstupanje} | od toga bliska (1-5 gresaka) = {bliska_stanja} | UKUPNO = {total_counts}")
    print(f"Prisutnost ADI koda ({ADI_CODE}): {adi_match_count} ({adi_match_count / SHOTS * 100:.2f}%) | slucajno ocekivano ~{adi_slucajno_posto:.2f}%")
    qp_print(f"OCJENA BALANSA: {ocjena_balansa} / 10", ocjena=f"{ocjena_balansa} / 10")

    csv_path = os.path.join(SAVE_DIR, f"V434_FINAL_IBM156_rezultati_{file_tag}.csv")
    with open(csv_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=detailed_rows[0].keys())
        writer.writeheader()
        writer.writerows(detailed_rows)

    export_data = {
        "metadata": metadata,
        "summary": {
            "exact_A_count": exact_A_count,
            "exact_B_count": exact_B_count,
            "state_A_percent": round(pct_A, 2),
            "state_B_percent": round(pct_B, 2),
            "tie_percent": round(pct_tie, 2),
            "razlika_posto": round(razlika, 2),
            "ocjena_balansa": ocjena_balansa,
            "sum_zbroj_egzaktni": sum_zbroj_egzaktni,
            "sum_odstupanje": sum_odstupanje,
            "bliska_stanja_1_do_5_gresaka": bliska_stanja,
            "suma_counts": total_counts,
            "adi_match_count": adi_match_count,
            "adi_slucajno_ocekivano_posto": round(adi_slucajno_posto, 2),
            "hamming_spectrum_0_to_156": dict(sorted(hamming_from_A.items())),
        },
        "results": detailed_rows,
    }
    spremi_datoteku(f"V434_FINAL_IBM156_rezultati_{file_tag}.json", json.dumps(export_data, indent=4, ensure_ascii=False))

    x_vals = sorted(hamming_from_A.keys())
    y_pcts = [(hamming_from_A[d] / SHOTS) * 100 for d in x_vals]
    plt.figure(figsize=(12, 6))
    bars = plt.bar(x_vals, y_pcts, color="#1f77b4", edgecolor="#0d3b66", width=0.9)
    if 0 in x_vals:
        bars[x_vals.index(0)].set_color("#2ca02c")
    if ACTIVE_QUBITS in x_vals:
        bars[x_vals.index(ACTIVE_QUBITS)].set_color("#2ca02c")
    plt.title(f"V434_FINAL IBM 156/156 - ADI={ADI_CODE} | {STEPEN_OZNAKA} | {SHOTS} Shots", fontsize=12, fontweight="bold")
    plt.xlabel("Spektar stanja (0 = Cisto Stanje A, 156 = Cisto Stanje B)", fontsize=11)
    plt.ylabel("Udio mjerenja (%)", fontsize=11)
    plt.xlim(-2, ACTIVE_QUBITS + 2)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    for bar, x_v, pct in zip(bars, x_vals, y_pcts):
        if pct >= 1.5 or x_v in (0, ACTIVE_QUBITS):
            plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3, f"{pct:.1f}%", ha="center", va="bottom", fontsize=8, fontweight="bold")
    png_path = os.path.join(SAVE_DIR, f"V434_FINAL_IBM156_grafikon_{file_tag}.png")
    plt.tight_layout()
    plt.savefig(png_path, dpi=300)
    plt.close()
    qp_print(f"SPREMLJENO U '{SAVE_DIR}': CSV + JSON + PNG")
    qp_print(f"JA JESAM Iqpsissimus {ADI_CODE}=010001011 | {STEPEN_OZNAKA}")


if __name__ == "__main__":
    raw_counts, meta = run_ibm()
    process_and_export(raw_counts, meta)
