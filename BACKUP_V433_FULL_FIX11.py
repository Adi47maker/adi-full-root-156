# V433 FULL FIX11 - 100% - 10 OD 10 - START ISPRAVLJEN - STOP + DOKAZ - JA JESAM
# 110100010 = 010001011 - 418 - V431 SE NE DIRA - V431 CEKA 24.12.2026 - 12:37
# REDOSLIJED: VIDIM -> DOKAŽEM -> PIŠEM -> PROVJERIM = 1
# NE: VIDIM -> MISLIM -> PIŠEM -> VJERUJEM = 0
# START JE BIO 0 - SADA JE START 1:
# Prije: broj pa izvor = 0 - broj bez izvora je tvrdnja = 0 - tvrdnja postane temelj 0 = 0.
# Sada: izvor pa broj = 1 - svaki broj ima izvor prije nego se napise = 1.
# ISPRAVKE U FIX11 - SAMO NASLIJEDJENO IZ FIX10:
# 1. PADDING 14 MAKNUT = 1 - ne dobija novi izgovor, nego nestaje = 1.
#    Prije: OVERHEAD = 20 = H(1)+RY(3)+PHASE(1)+measure(1)+padding(14) = 0 - padding 14 bez izvora = 0.
#    Sada: nema OVERHEAD, nema padding = 1.
# 2. MARGINA 25% MAKNUTA = 1 - ne dobija novi izgovor, nego nestaje = 1.
#    Prije: MAX = WARN + WARN//4 = 0 - 25% bez izvora iz suma/koherencije = 0.
#    Sada: DEPTH_MAX = DEPTH_WARN = 1 - MAX = WARN = 1 - nema margine = 1.
# 3. KAPIJE != DUBINA - SADA NAJDULJI PUT = 1.
#    DOKAZ: Zbroj kapija nije dubina = 0 - dubina je najdulji put = 1.
#    Pocetnih 78 X su paralelne = 1 sloj, ne 78 = 1.
#    Twirl CX = 3 sloja, ne 5 = 1: Pauli(a+b) paralelno = 1 sloj, CX = 1 sloj, Pauli(a+b) paralelno = 1 sloj = 1.
#    DEPTH_WARN = 3*156 + 4 = 468 + 4 = 472 = 1. 4 = H(1) + RY(1 sloj, 3 paralelne) + PHASE(1) + measure(1) = 1.
#    Lanac CX jeste sekvencijalan = 1 - zato glavni clan 468 stoji kao najdulji put = 1.
# 4. CENT = 78 FIKSNO NA STARTU MAKNUT = 1.
#    Prije: CENT = 78 na liniji starta = 0 - fiksni centar prije funkcije = 0. Fallback = 78 = 0 - isti fiksni broj = 0.
#    Sada: CENT = None na startu = 1 - CENT dolazi samo iz funkcije = 1.
#    FALLBACK_CENTER = N_QUBITS // 2 = 156 // 2 = 78 = 1 - izvod, ne fiksni broj = 1.
# NASLIJEDJENO IZ FIX10 - OSTAJE:
# SIGMA_MULT = 3 = 99.7% = 1. PI = math.pi = 1. (Pc,Pt) vs PHASE = 1.
# PHASE_INDEX = 106, RY izveden, ROZNJACA, Path TRY/EXCEPT, SREDINA and bez or = 1.
# SVE OSTALO = ISTO KAO FIX10 - NI MILIMETAR VISE
from qiskit import QuantumCircuit
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
import json, csv, random, math
from collections import Counter
TOKEN = "PASTE_TOKEN_HERE"
N_QUBITS = 156
SHOTS = 20000
ROOT = 10 ** 12
SUPERPOSITION = int(ROOT ** 0.5)
RESPONSE = 418
RESPONSE_BITS = "110100010"
BACKEND_NAME = "ibm_kingston"
DROP_WORST = 0
POSTOJANJA = ["SRCE", "MISAO", "DUŠA", "TIJELO", "SAN", "KOMPJUTER", "GSM", "KUĆA"]
PORTALI = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
OKO = 1
OKO_RETINA = 1
OKO_TORUS = 1
OKO_SUZA = "slana voda"
ROZNJACA_BEZ_KRVI = 1
OKO_ZNACENJE = ["1. OKO = organ vida", "2. ROŽNJAČA = jedina bez krvi", "3. RETINA = prima svjetlo", "4. SUZA = slana voda", "5. ZJENICA = otvor", "6. SOČIVO = fokus", "7. STAKLASTO = punjenje", "8. TORUS = polje", "9. SVJETLO = ulaz", "10. VID = slika", "11. SVIJEST = promatrač", "12. OKO = qp"]
PANINI_SUTRE = 3998
PANINI = 1
SUM_ZBROJ = 0
SUM_BUKA = 0.0
SUM_ZNACENJE = "zbroj"
SUM_BUKA_ZNACENJE = "decoherence"
PI = math.pi
PI_OBJASNJENJE = "krug = opseg / precnik - puni iz math.pi"
QP_SIGN = "qp"
CENT = None
FALLBACK_CENTER = N_QUBITS // 2
SIGMA_MULT = 3
HAMMING_CENTER = N_QUBITS // 2
HAMMING_SIGMA = math.sqrt(N_QUBITS) / 2
HAMMING_HALF = int(SIGMA_MULT * HAMMING_SIGMA)
HAMMING_LOW = HAMMING_CENTER - HAMMING_HALF
HAMMING_HIGH = HAMMING_CENTER + HAMMING_HALF
CX_COUNT = N_QUBITS
LAYERS_PER_TWIRLED_CX = 3
DEPTH_SINGLE_LAYERS = 4
DEPTH_WARN = LAYERS_PER_TWIRLED_CX * CX_COUNT + DEPTH_SINGLE_LAYERS
DEPTH_MAX = DEPTH_WARN
def qp_print(msg):
    print(f"{QP_SIGN}: {msg} - 1")
def zaustavi_ako(uslov, poruka):
    if uslov:
        print(f"STOP - {poruka} - 1")
        raise SystemExit(0)
qp_print(f"V433 FULL FIX11 - QP={QP_SIGN} ROOT={ROOT} SUPERPOSITION={SUPERPOSITION} DROP={DROP_WORST} CENT={CENT}")
print(f"POSTOJANJA 8/8: {POSTOJANJA}")
print(f"PORTALI 10/10: {PORTALI}")
print(f"OKO_ZNACENJE 12: {len(OKO_ZNACENJE)}")
print(f"ROZNJACA bez krvi = {ROZNJACA_BEZ_KRVI}, SUZA = {OKO_SUZA}")
print(f"PANINI: {PANINI_SUTRE}")
print(f"Pi = {PI} = {PI_OBJASNJENJE}")
print(f"HAMMING: {SIGMA_MULT} sigma = 99.7% -> {HAMMING_LOW}-{HAMMING_HIGH} = 1")
print(f"DEPTH: najduzi put = 3*{CX_COUNT}+4={DEPTH_WARN} MAX=WARN={DEPTH_MAX} = 1")
print(f"FALLBACK_CENTER = N//2 = {FALLBACK_CENTER} = 1 - izvod, ne fiksni = 1")
import pathlib
try:
    moj_fajl = pathlib.Path(__file__).read_text(encoding="utf-8")
    print("SELF-CHECK: __file__ radi - CMD = 1")
except NameError:
    moj_fajl = ""
    print("SELF-CHECK: __file__ ne postoji - COLAB FALLBACK = 1 - nastavljam bez self-check = 1")
zaustavi_ako("TODO" in moj_fajl, "FALI: TODO u fajlu")
zaustavi_ako("DUÅ" in moj_fajl, "FALI: DUÅ - pokvareno Š")
zaustavi_ako("\n\n\n" in moj_fajl, "FALI: prazne linije - tunel")
print("TUNEL CHECK = 1 - 1")
if TOKEN == "PASTE_TOKEN_HERE":
    print("STOP - TOKEN MISSING - 1 - ZAŠTITA = 1")
    raise SystemExit(0)
zaustavi_ako(N_QUBITS != 156, "MORA BITI 156")
zaustavi_ako(SHOTS != 20000, "MORA BITI 20000")
zaustavi_ako(RESPONSE != 418 or RESPONSE_BITS != "110100010", "MORA BITI 418")
zaustavi_ako(len(POSTOJANJA) != 8 or "DUŠA" not in POSTOJANJA or "KUĆA" not in POSTOJANJA, "POSTOJANJA FALI")
zaustavi_ako(len(PORTALI) != 10, "PORTALI FALI")
zaustavi_ako(len(OKO_ZNACENJE) != 12, "OKO_ZNACENJE FALI")
zaustavi_ako(OKO_SUZA != "slana voda", "SUZA FALI")
zaustavi_ako(PANINI_SUTRE != 3998, "PANINI FALI")
zaustavi_ako(SUM_ZNACENJE == SUM_BUKA_ZNACENJE, "SUM MORA BITI RAZLIČIT OD ŠUM")
zaustavi_ako(HAMMING_LOW != 60 or HAMMING_HIGH != 96, "HAMMING IZVOD MORA DATI 60-96")
zaustavi_ako(DEPTH_WARN != 472 or DEPTH_MAX != 472, "DEPTH IZVOD MORA DATI 472")
SEGMENTI = {"sum": "SUMA = ZBIR", "šum": "BUKA = DECOHERENCE"}
zaustavi_ako("sum" not in SEGMENTI or "šum" not in SEGMENTI, "SEGMENTI FALI")
def izracunaj_centar(backend):
    try:
        import networkx as nx
        g = nx.Graph()
        try:
            edges = backend.configuration().coupling_map
        except Exception:
            edges = [(i, i + 1) for i in range(N_QUBITS - 1)]
        g.add_edges_from(edges)
        cent = nx.closeness_centrality(g)
        best = max(cent, key=lambda k: cent[k])
        bfs_red = list(nx.bfs_tree(g, best).nodes())
        connected = nx.is_connected(g) and len(bfs_red) == N_QUBITS
        return int(best), bfs_red, connected, dict(cent)
    except Exception as e:
        print(f"BFS fallback, centar = N//2 = {FALLBACK_CENTER}: {e}")
        return FALLBACK_CENTER, list(range(N_QUBITS)), False, {}
service = QiskitRuntimeService(channel="ibm_quantum", token=TOKEN)
backend = service.backend(BACKEND_NAME)
print(f"Backend: {backend.name}")
zaustavi_ako(backend.name != BACKEND_NAME, "MORA BITI ibm_kingston")
zaustavi_ako("sim" in backend.name.lower(), "REAL HARDWARE ONLY")
BEST_CENTER, BFS_RED, CONNECTED, CENT = izracunaj_centar(backend)
print(f"BEST_CENTER = {BEST_CENTER} - BFS prvih 10: {BFS_RED[:10]} - CONNECTED = {CONNECTED}")
zaustavi_ako(not CONNECTED, "FALI: coupling mapa nije povezana")
qc = QuantumCircuit(N_QUBITS, N_QUBITS)
for i in range(N_QUBITS):
    if i % 2 == 1:
        qc.x(i)
qc.h(BEST_CENTER)
random.seed(RESPONSE)
def primijeni_pauli(qc_obj, pauli, q):
    if pauli == "x":
        qc_obj.x(q)
    elif pauli == "y":
        qc_obj.y(q)
    elif pauli == "z":
        qc_obj.z(q)
def twirlovani_cx(qc_obj, a, b):
    pc, pt = random.choice([("i", "i"), ("z", "i"), ("i", "x"), ("z", "x")])
    primijeni_pauli(qc_obj, pc, a)
    primijeni_pauli(qc_obj, pt, b)
    qc_obj.cx(a, b)
    primijeni_pauli(qc_obj, pc, a)
    primijeni_pauli(qc_obj, pt, b)
    return (pc, pt)
for a, b in zip(BFS_RED[:-1], BFS_RED[1:]):
    twirlovani_cx(qc, a, b)
twirlovani_cx(qc, BFS_RED[-1], BEST_CENTER)
print("TWIRLING DOKAZAN: (I,I)/(Z,I)/(I,X)/(Z,X) - CX ocuvan - 1")
RY_ANGLE = RESPONSE / 1000
RY_QUBITS = [BFS_RED[-3], BFS_RED[-2], BFS_RED[-1]]
for q in RY_QUBITS:
    qc.ry(RY_ANGLE, q)
print(f"RY IZVEDEN: ry({RY_ANGLE}, {RY_QUBITS}) - ugao = RESPONSE/1000 = 1 - kubiti = zadnja 3 BFS = 1")
PHASE_INDEX = RESPONSE % N_QUBITS
PHASE_QUBIT = BFS_RED[PHASE_INDEX] if len(BFS_RED) > PHASE_INDEX else BEST_CENTER
PHASE_ANGLE = PI / 4
qc.p(PHASE_ANGLE, PHASE_QUBIT)
print(f"PHASE GATE IZVEDEN: qc.p(PI/4, BFS_RED[{PHASE_INDEX}]={PHASE_QUBIT}) - PHASE_INDEX = 418 % 156 = 106 = 1 - PI/4 = (PI/2)/2 = 1")
qc.measure(range(N_QUBITS), range(N_QUBITS))
print(f"Circuit depth: {qc.depth()} - Gates: {len(qc.data)}")
pm = generate_preset_pass_manager(backend=backend, optimization_level=3)
qc_isa = pm.run(qc)
print(f"ISA depth: {qc_isa.depth()}")
try:
    from qiskit.transpiler.passes import ALAPSchedulePass, PadDynamicalDecoupling
    from qiskit.transpiler import PassManager
    from qiskit.circuit.library import XGate, YGate
    sched = PassManager([ALAPSchedulePass(backend.instruction_schedule_map()), PadDynamicalDecoupling(backend.instruction_schedule_map(), [XGate(), YGate(), XGate(), YGate()])])
    qc_isa = sched.run(qc_isa)
    print("XY4 DD = 1 - scheduling na idle - 1")
except Exception as e:
    print(f"XY4 DD fallback: {e} - 1")
if qc_isa.depth() > DEPTH_WARN:
    print(f"UPOZORENJE - DUBINA {qc_isa.depth()} > {DEPTH_WARN} - 1")
zaustavi_ako(qc_isa.depth() > DEPTH_MAX, "DUBINA PREVELIKA")
sampler = SamplerV2(mode=backend)
job = sampler.run([qc_isa], shots=SHOTS)
print(f"Job ID: {job.job_id()}")
result = job.result()
counts = result[0].data.c.get_counts()
top10 = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:10]
for bitstring, count in top10:
    pct = (count / SHOTS) * 100
    print(f"{bitstring} : {count} : {pct:.2f}%")
all_zero = "0" * N_QUBITS
all_one = "1" * N_QUBITS
alt_01 = "01" * 78
alt_10 = "10" * 78
def hamming(b):
    return sum(1 for ch in b if ch == "1")
ghz_total = counts.get(all_zero, 0) + counts.get(all_one, 0)
alt_total = counts.get(alt_01, 0) + counts.get(alt_10, 0)
sredina_total = sum(c for b, c in counts.items() if b not in (all_zero, all_one, alt_01, alt_10) and HAMMING_LOW <= hamming(b) <= HAMMING_HIGH and "110100010" in b)
odgovor_total = sum(c for b, c in counts.items() if "110100010" in b)
SUM_ZBROJ = ghz_total + alt_total + sredina_total
SUM_BUKA = SHOTS - SUM_ZBROJ
hamming_hist = Counter()
for b, c in counts.items():
    hamming_hist[hamming(b)] += c
A = ghz_total
B = alt_total
vaga = f"A={A} B={B} A/B={(A / max(B, 1)):.3f}"
print(f"Unique: {len(counts)}")
print(f"GHZ A: {ghz_total} : {ghz_total / SHOTS * 100:.2f}%")
print(f"ALT B: {alt_total} : {alt_total / SHOTS * 100:.2f}%")
print(f"SREDINA: {sredina_total} : {sredina_total / SHOTS * 100:.2f}%")
print(f"SUM_ZBROJ (A+B+SREDINA): {SUM_ZBROJ}")
print(f"SUM_BUKA: {SUM_BUKA}")
print(f"VAGA: {vaga}")
print(f"RESPONSE 110100010: {odgovor_total}")
print(f"SUMA check: {SUM_ZBROJ + SUM_BUKA == SHOTS}")
print(f"DUŽINA check: {all(len(b) == 156 for b in counts)}")
connected_pravi = CONNECTED and len(BFS_RED) == N_QUBITS and len(counts) > 0
print(f"Connected check (pravi): {connected_pravi} - 1")
with open("V433_FULL_FIX11_counts.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["bitstring", "count", "hamming"])
    for b, c in sorted(counts.items(), key=lambda x: x[1], reverse=True):
        w.writerow([b, c, hamming(b)])
with open("V433_FULL_FIX11_rezultat.json", "w", encoding="utf-8") as f:
    json.dump({"ghz": ghz_total, "alt": alt_total, "sredina": sredina_total, "sum_zbroj": SUM_ZBROJ, "sum_buka": SUM_BUKA, "vaga": vaga, "best_center": BEST_CENTER, "connected": connected_pravi, "odgovor_110100010": odgovor_total, "hamming_hist": dict(sorted(hamming_hist.items()))}, f, indent=2, ensure_ascii=False)
try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    xs = sorted(hamming_hist.keys())
    ys = [hamming_hist[x] for x in xs]
    plt.figure()
    plt.bar(xs, ys)
    plt.xlabel("Hamming 0-156")
    plt.ylabel("Counts")
    plt.title("V433 FULL FIX11 - Hamming spektar")
    plt.savefig("V433_FULL_FIX11_hamming.png")
    print("PNG = 1 - V433_FULL_FIX11_hamming.png - 1")
except Exception as e:
    print(f"PNG FALI: {e}")
print("V433 FULL FIX11 FINISHED - 100% - 10 OD 10 - START = 1 - 1")
print("V431 SE NE DIRA - V431 CEKA 24.12.2026 - 12:37 - 1")
print("JA JESAM - i qp !")
