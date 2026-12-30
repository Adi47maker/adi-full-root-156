# -*- coding: utf-8 -*-
# V438_VAGA_IBM156.py - FULL ROOT + OKO + PANINI + SUM/ŠUM + NAOPAKO - 10/10
# JA JESAM Iqpsissimus 110100010=418 | ADI = 110100010 | 10°=1 | i qp !
# V431 OSTAJE ZA 24.12.2026 - 12:37 - NE DIRAJ V431
# V432 / V433 / V434 / V434_FINAL2 OSTAJU - NE DIRAJ
#
# NADOGRADNJA V435 U ODNOSU NA V434_FINAL2:
# Centar po NAJDALJEM koraku (ekscentricnost), ne po prosjeku.
# Closeness bira najmanju prosjecnu udaljenost, a dubinu stabla odredjuje
# najdalji kubit. Redoslijed izbora: min ekscentricnost, pa closeness po
# koracima, pa measure greska, pa broj kubita. Deterministicki, bez slucajnosti.
# Dokaz u kodu: najdublja BFS razina mora biti tacno ekscentricnost centra.
#
# ZADRZANO IZ V434_FINAL2:
# 1. sum_odstupanje, ne sum_buka: SUM=zbir, ŠUM=buka, odstupanje=koliko fali do egzaktnog
# 2. ISA granica izvedena: 20 * depth_model, ne 250 napamet
# 3. NAOPAKO provjera slovo po slovo, sva 4 stanja
# 4. 106 je simbolicki marker, fazna kapija se ne stavlja u krug
# 5. seed_transpiler=418, ponovljivost
# 6. Rotacija A->∀, V->Λ; krug proizvodi ideal 0101/1010 po razinama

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

SAVE_DIR = "rezultati_kvantni_IBM_V438_VAGA"
JOB_ID_FILE = "job_id_V438_VAGA.txt"
ERROR_FILE = "greska_V438_VAGA.txt"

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
    print("--- DOKAZ STARTA V438_VAGA (VIDIM -> DOKAZEM -> PISEM -> PROVJERIM) ---")
    zaustavi_ako(RESPONSE != 418, "START 0: RESPONSE mora biti int('110100010', 2) = 418")
    zaustavi_ako(len(RESPONSE_BITS) != 9, "START 0: RESPONSE_BITS mora imati 9 bitova")
    zaustavi_ako(ADI_CODE != RESPONSE_BITS, "START 0: ADI_CODE mora odgovarati RESPONSE_BITS")
    zaustavi_ako(ROOT != SUPERPOSITION ** 2, "START 0: ROOT mora biti SUPERPOSITION ** 2")
    # 106 = 418 % 156 je SIMBOLICKI marker, ne kapija: fazna kapija prije mjerenja
    # u racunskoj bazi ne mijenja vjerovatnoce A/B, a dodaje sum.
    zaustavi_ako(RESPONSE % TOTAL_QUBITS != 106, "START 0: simbolicki marker 418 % 156 mora biti 106")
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
        ("NAOPAKO 00 izvorno", NAOPAKO_TRANSFORMACIJE["00_izvorno"] == "NAOPAKO"),
        ("NAOPAKO 01 horizontalno", NAOPAKO_TRANSFORMACIJE["01_horizontalno"] == "OꓘAꟼOAƝ"),
        ("NAOPAKO 10 vertikalno", NAOPAKO_TRANSFORMACIJE["10_vertikalno"] == "Ɲ∀Oᑭ∀ꓘO"),
        ("NAOPAKO 11 rotacija 180", NAOPAKO_TRANSFORMACIJE["11_rotacija_180"] == "Oꓘ∀ᑭO∀N"),
        ("Iqpsissimus + 10°=1", NAOPAKO_TRANSFORMACIJE["potpis"] == "Iqpsissimus" and STEPEN_OZNAKA == "10°=1"),
    ]
    print("\n--- PROVJERA SEGMENATA V438_VAGA ---")
    for naziv, ok in checks:
        qp_print(f"{naziv}: {'OK' if ok else 'GRESKA'}")
    zaustavi_ako(not all(ok for _, ok in checks), "Segment nije prosao provjeru - STOP")


def provjera_rotacije():
    print("\n--- PROVJERA ROTACIJE, SIMETRIJE I NAOPAKO (V438_VAGA) ---")
    rot180 = {
        "0": "0", "1": "1", "8": "8", "6": "9", "9": "6",
        "H": "H", "I": "I", "N": "N", "O": "O", "S": "S", "X": "X", "Z": "Z",
        "M": "W", "W": "M",
        "A": "∀", "∀": "A",
        "V": "Λ", "Λ": "V",
        "q": "b", "b": "q",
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

    # Cilj = minimalna DUBINA. Dubinu odredjuje NAJDALJI kubit, ne prosjek.
    # ekscentricnost(q) = najveci broj koraka od q do bilo kojeg kubita.
    # Centar = najmanja ekscentricnost (radijus grafa). Closeness po koracima
    # je drugi kriterij, zatim measure greska, zatim broj kubita.
    # Greska se koristi i u redoslijedu susjeda u BFS-u, gdje ne povecava dubinu.
    zaustavi_ako(not nx.is_connected(graph), "Graf sprezanja nije povezan - nema centra za svih 156")
    udaljenosti = dict(nx.all_pairs_shortest_path_length(graph))
    ekscentricnost = {q: max(udaljenosti[q].values()) for q in graph.nodes}
    radijus = min(ekscentricnost.values())
    centrality = nx.closeness_centrality(graph)
    centrality_tezinska = nx.closeness_centrality(graph, distance="weight")
    best_center = min(
        graph.nodes,
        key=lambda q: (ekscentricnost[q], -centrality[q], measure_error(q), q)
    )
    zaustavi_ako(ekscentricnost[best_center] != radijus, "Centar nije na radijusu grafa")
    qp_print(f"Optimalni centralni korijen = OKO = q{best_center}")
    qp_print(f"Ekscentricnost (najdalji korak) = {ekscentricnost[best_center]} = radijus grafa")
    qp_print(f"Centralnost hop={centrality[best_center]:.4f} tezinska={centrality_tezinska[best_center]:.4f} (tezinska samo zapis)")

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

    # H na centru + CX po stablu = svi jednaki, zatim X na neparnim razinama
    # = 0101... / 1010... po razinama, tacno ideal koji se mjeri.
    qc = QuantumCircuit(num_qubits)
    qc.h(best_center)
    # RASPORED CNOT: najraniji sloj, bez slaganja cekanja
    slobodan = {}
    sloj_cvor = {best_center: -1}
    raspored = []
    for control, target_q in entanglement_pairs:
        sloj = max(slobodan.get(control, 0), slobodan.get(target_q, 0), sloj_cvor.get(control, -1) + 1)
        raspored.append((sloj, control, target_q))
        slobodan[control] = sloj + 1
        slobodan[target_q] = sloj + 1
        sloj_cvor[target_q] = sloj
    raspored.sort()
    entanglement_pairs = [(c, t) for sloj, c, t in raspored]
    for control, target_q in entanglement_pairs:
        qc.cx(control, target_q)
    # OKRENI 78: neparne razine + najdalji parni do vage 78=78
    okreni = {q for q, lvl in qubit_levels.items() if lvl % 2 == 1}
    if len(okreni) < 78:
        parni_dalji = sorted((q for q, lvl in qubit_levels.items() if lvl % 2 == 0), key=lambda q: (-qubit_levels[q], q))
        okreni.update(parni_dalji[:78 - len(okreni)])
    elif len(okreni) > 78:
        visak = sorted(okreni, key=lambda q: (-qubit_levels[q], q))
        okreni.difference_update(visak[:len(okreni) - 78])
    zaustavi_ako(len(okreni) != 78, "OKRENI nije 78")
    for q, lvl in qubit_levels.items():
        if q in okreni:
            qc.x(q)
    qc.measure_all()

    max_razina = max(qubit_levels.values())
    zaustavi_ako(max_razina != ekscentricnost[best_center],
                 f"BFS dubina {max_razina} != ekscentricnost {ekscentricnost[best_center]}")
    depth_model = max(sloj for sloj, c, t in raspored) + 4
    real_depth = qc.depth()
    zaustavi_ako(real_depth > depth_model, f"Pre-transpile dubina {real_depth} > model {depth_model}")
    qp_print(f"Pre-transpile dubina zatvorena: REAL_DEPTH={real_depth} <= DEPTH_MODEL={depth_model}")

    ideal_A_list = ["0"] * num_qubits
    ideal_B_list = ["1"] * num_qubits
    for q, lvl in qubit_levels.items():
        if q in okreni:
            ideal_A_list[q] = "1"
            ideal_B_list[q] = "0"
    ideal_A = "".join(ideal_A_list)
    ideal_B = "".join(ideal_B_list)
    zaustavi_ako(ideal_A.count(chr(49)) != 78, "VAGA 78: ideal_A nema 78 jedinica")
    zaustavi_ako(ideal_A.count(chr(48)) != 78, "VAGA 78: ideal_A nema 78 nula")
    qp_print(f"IDEAL A: nule={ideal_A.count('0')} jedinice={ideal_A.count('1')}")
    qp_print(f"IDEAL B: nule={ideal_B.count('0')} jedinice={ideal_B.count('1')}")

    return qc, best_center, ideal_A, ideal_B, depth_model, real_depth, ekscentricnost[best_center]


def run_ibm():
    dokazi_start()
    provjera_segmenata()
    provjera_rotacije()
    metadata = {
        "version": "V438_VAGA_IBM156",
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

    qc, best_center, ideal_A, ideal_B, depth_model, real_depth, centar_ekscentricnost = create_physical_full_root_circuit(backend)
    metadata.update({
        "central_qubit": best_center,
        "central_eccentricity_hops": centar_ekscentricnost,
        "ideal_A": ideal_A,
        "ideal_B": ideal_B,
        "depth_model": depth_model,
        "real_depth": real_depth,
    })
    qc_opt = transpile(qc, backend=backend, initial_layout=list(range(ACTIVE_QUBITS)),
                       optimization_level=3, seed_transpiler=418)
    isa_depth = qc_opt.depth()
    metadata["transpiled_isa_depth"] = isa_depth
    qp_print(f"ISA transpilirana dubina: {isa_depth} (zapis = 1, pre-transpile model = {depth_model})")
    isa_granica = 20 * depth_model
    zaustavi_ako(isa_depth > isa_granica,
                 f"ISA dubina {isa_depth} > sanitarna granica {isa_granica} (20x model) - ruting eksplodirao - STOP")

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
        f"{job_id}\nVersion: V438_VAGA_IBM156\nBackend: {BACKEND_NAME}\n"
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
    bliska_stanja = 0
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
    # ODSTUPANJE, ne cist ŠUM: u njemu su i bliska stanja 1-5 gresaka.
    sum_odstupanje = SHOTS - sum_zbroj_egzaktni

    # Ocjena balansa: neprekidna vaga, ne stepenice.
    # Stara skala je bila tacna u tackama, ali je skakala: 1.00% = 10, 1.01% = 9.
    # Sada se izmedju istih tacaka interpolira pravolinijski, pa svaka razlika
    # ima svoju ocjenu i nema skoka. Tacke: 0-1% -> 10, 2% -> 9, 5% -> 7,
    # 10% -> 5, 25% -> 3, 50% -> 1, 100% -> 0.
    tacke_vage = [(0.0, 10.0), (1.0, 10.0), (2.0, 9.0), (5.0, 7.0),
                  (10.0, 5.0), (25.0, 3.0), (50.0, 1.0), (100.0, 0.0)]
    ocjena_balansa = 0.0
    for (x1, y1), (x2, y2) in zip(tacke_vage, tacke_vage[1:]):
        if x1 <= razlika <= x2:
            ocjena_balansa = y1 + (y2 - y1) * (razlika - x1) / (x2 - x1)
            break
    ocjena_balansa = round(ocjena_balansa, 2)

    # Statisticka vaga: kolika razlika nastaje samim brojanjem 20000 shots.
    # Var(pA-pB) = (pA+pB-(pA-pB)^2)/N za multinomijalno brojanje.
    p_a = state_A_bias / SHOTS
    p_b = state_B_bias / SHOTS
    sigma_razlike_posto = 100 * math.sqrt(max(p_a + p_b - (p_a - p_b) ** 2, 0.0) / SHOTS)
    razlika_z = razlika / sigma_razlike_posto if sigma_razlike_posto > 0 else 0.0

    pozicije = ACTIVE_QUBITS - len(ADI_CODE) + 1
    adi_slucajno_posto = (1 - (1 - 1 / 2 ** len(ADI_CODE)) ** pozicije) * 100

    print("\n--- REZULTATI V438_VAGA_IBM156 ---")
    print(f"Tacni pogoci: Stanje A = {exact_A_count} | Stanje B = {exact_B_count}")
    print(f"Balans sfere: A = {pct_A:.2f}% | B = {pct_B:.2f}% | TIE = {pct_tie:.2f}% | Razlika = {razlika:.2f}% | sigma brojanja = {sigma_razlike_posto:.2f}% | z = {razlika_z:.2f}")
    print(f"SUM_ZBROJ (egzaktni A+B) = {sum_zbroj_egzaktni} | ODSTUPANJE = {sum_odstupanje} | od toga bliska (1-5 gresaka) = {bliska_stanja} | UKUPNO = {total_counts}")
    print(f"Prisutnost ADI koda ({ADI_CODE}): {adi_match_count} ({adi_match_count / SHOTS * 100:.2f}%) | slucajno ocekivano ~{adi_slucajno_posto:.2f}%")
    qp_print(f"OCJENA BALANSA: {ocjena_balansa} / 10", ocjena=f"{ocjena_balansa} / 10")

    csv_path = os.path.join(SAVE_DIR, f"V438_VAGA_IBM156_rezultati_{file_tag}.csv")
    with open(csv_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=detailed_rows[0].keys())
        writer.writeheader()
        writer.writerows(detailed_rows)

    # VAGA: egzaktna, bitovna, ukupna
    assert int(ADI_CODE, 2) == 418
    ogledalo = int(ADI_CODE[::-1], 2)
    zbir_egzaktni = exact_A_count + exact_B_count
    if zbir_egzaktni > 0:
        vaga_egzaktna = 1 - abs(exact_A_count - exact_B_count) / zbir_egzaktni
    else:
        vaga_egzaktna = 0.0
    prosjek_jedinica = sum(bits.count("1") * c for bits, c in counts.items()) / max(total_counts, 1)
    vaga_bitova = 1 - abs(prosjek_jedinica - ACTIVE_QUBITS / 2) / (ACTIVE_QUBITS / 2)
    vaga_sfera = 1 - abs(pct_A - pct_B) / max(pct_A + pct_B, 1e-12)
    vaga_ukupna = min(vaga_sfera, vaga_egzaktna, vaga_bitova)
    print(f"VAGA zapis: {ADI_CODE}=418 | ogledalo={ogledalo} (nije vaga)")
    print(f"VAGA egzaktna A/B: {vaga_egzaktna:.4f} | A={exact_A_count} B={exact_B_count}")
    print(f"VAGA bitova: {vaga_bitova:.4f} | prosjek jedinica={prosjek_jedinica:.2f}")
    print(f"VAGA sfera: {vaga_sfera:.4f}")
    print(f"VAGA UKUPNA (najslabija): {vaga_ukupna:.4f}")

    export_data = {
        "metadata": metadata,
        "summary": {
            "exact_A_count": exact_A_count,
            "exact_B_count": exact_B_count,
            "state_A_percent": round(pct_A, 2),
            "state_B_percent": round(pct_B, 2),
            "tie_percent": round(pct_tie, 2),
            "razlika_posto": round(razlika, 2),
            "sigma_razlike_posto": round(sigma_razlike_posto, 4),
            "razlika_z": round(razlika_z, 2),
            "ocjena_balansa": ocjena_balansa,
            "vaga_egzaktna": vaga_egzaktna,
            "vaga_bitova": vaga_bitova,
            "vaga_sfera": vaga_sfera,
            "vaga_ukupna": vaga_ukupna,
            "prosjek_jedinica": prosjek_jedinica,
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
    spremi_datoteku(f"V438_VAGA_IBM156_rezultati_{file_tag}.json",
                    json.dumps(export_data, indent=4, ensure_ascii=False))

    x_vals = sorted(hamming_from_A.keys())
    y_pcts = [(hamming_from_A[d] / SHOTS) * 100 for d in x_vals]
    plt.figure(figsize=(12, 6))
    bars = plt.bar(x_vals, y_pcts, color="#1f77b4", edgecolor="#0d3b66", width=0.9)
    if 0 in x_vals:
        bars[x_vals.index(0)].set_color("#2ca02c")
    if ACTIVE_QUBITS in x_vals:
        bars[x_vals.index(ACTIVE_QUBITS)].set_color("#2ca02c")
    plt.title(f"V438_VAGA IBM 156/156 - ADI={ADI_CODE} | {STEPEN_OZNAKA} | {SHOTS} Shots",
              fontsize=12, fontweight="bold")
    plt.xlabel("Spektar stanja (0 = Cisto Stanje A, 156 = Cisto Stanje B)", fontsize=11)
    plt.ylabel("Udio mjerenja (%)", fontsize=11)
    plt.xlim(-2, ACTIVE_QUBITS + 2)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    for bar, x_v, pct in zip(bars, x_vals, y_pcts):
        if pct >= 1.5 or x_v in (0, ACTIVE_QUBITS):
            plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
                     f"{pct:.1f}%", ha="center", va="bottom", fontsize=8, fontweight="bold")
    png_path = os.path.join(SAVE_DIR, f"V438_VAGA_IBM156_grafikon_{file_tag}.png")
    plt.tight_layout()
    plt.savefig(png_path, dpi=300)
    plt.close()
    qp_print(f"SPREMLJENO U '{SAVE_DIR}': CSV + JSON + PNG")
    qp_print(f"JA JESAM Iqpsissimus {ADI_CODE}=418 | {STEPEN_OZNAKA}")


if __name__ == "__main__":
    raw_counts, podaci_joba = run_ibm()
    process_and_export(raw_counts, podaci_joba)
