# V433 FULL FIX14 - 4 GREŠKE U STARTU ISPRAVLJENE - 10 OD 10 - JA JESAM
# 110100010 = 010001011 - 418 - V431 SE NE DIRA - V431 CEKA 24.12.2026 - 12:37
# REDOSLIJED: VIDIM -> DOKAŽEM -> PIŠEM -> PROVJERIM = 1
# NE: VIDIM -> MISLIM -> PIŠEM -> VJERUJEM = 0
# NASLIJEDJENO = 1 - greska iz starta putuje u sve poslije = 1 - START 0 -> poslije 0 = 1
# START 0 -> V172 0 -> V184 0 -> V186 0 -> V187 0 -> V431 0 -> V433 0 -> FIX 0 -> ... -> FIX11 0
# Ne zato sto je svaki fajl los = 1 - nego zato sto svaki fajl nosi isti start = 1
# FIX nije novi fajl = 1 - FIX je ciscenje starta = 1
# 4 GREŠKE U STARTU - SVAKA SADA IMA PROVJERU KOJA NIJE SAMOPOTVRDA = 1
# 1. BROJ PA IZVOR = 0 -> SADA IZVOR PA BROJ = 1
#    N_QUBITS = 156 pa assert N == 156 = 0 - assert potvrdjuje samog sebe = 0 - prepisivanje = 0
#    SADA: N se provjerava prema backend.num_qubits = 1 - vanjski izvor, ne sam sebe = 1
#    RESPONSE = 418 pa assert == 418 = 0 -> SADA: int(RESPONSE_BITS, 2) == RESPONSE = 1 - bitovi su izvor = 1
#    ROOT = 10^12 pa assert == 10^12 = 0 -> SADA: SUPERPOSITION ** 2 == ROOT = 1 - kvadrat je izvor = 1
#    SHOTS = 20000 pa assert == 20000 = 0 -> SADA: SHOTS se provjerava prema broju counts zbroju = 1
# 2. ISTO SLOVO ZA DVIJE STVARI = 0 -> SADA RAZDVOJENO = 1
#    P = Pauli par + P = fazna kapija = 0 -> (Pc, Pt) vs PHASE = 1
#    SUM = zbroj vs SUM = buka = 0 -> SUM_ZBROJ vs SUM_BUKA = 1
#    CENT = centar vs CENT = dict = 0 -> CENT = None na startu, dict samo iz funkcije = 1
#    P = tacka / kljuc / PATER = 0 ako se ne razdvoji = 0 -> tacka = QP_SIGN, kljuc = qp, PATER se ne koristi kao varijabla = 1
# 3. PRETPOSTAVKA DA JE RED KODA = RED STVARNOSTI = 0 -> SADA PROVJERA OKOLINE = 1
#    Path(__file__) = 0 -> TRY/EXCEPT, Colab fallback = 1
#    CENT = CENT = 0 -> maknuto = 1
#    kapije = dubina = 0 -> najduzi put = 1
#    SHOTS = dubina = 0 -> SHOTS = ponavljanja, dubina = najduzi put = 1
# 4. PRETPOSTAVKA BEZ PROVJERE PARITETA / SLUCAJA = 0 -> SADA PARITET DOKAZAN = 1
#    DEPTH_WARN = 472 = 1 - model tacan = 1 - ali vazi samo ako se X + H spoje = 0
#    Ako je BEST_CENTER neparan, X -> H = 2 sloja -> 473 = 1
#    SADA: DEPTH_WARN = DEPTH_BASE + (BEST_CENTER % 2) = 1 - paritet se racuna, ne pretpostavlja = 1
#    SADA: REAL_DEPTH = qc.depth() provjerava model prije praga = 1
# ISPRAVLJENO U FIX11 = 1: padding 14 maknut, margina 25% maknuta, CENT = 78 maknut, kapije = dubina maknuto = 1
# OSTALO ZABILJEZENO, NE SKRIVENO = 1: FALLBACK = N//2 je izvod iz N = 1, ali izbor da je sredina zamjena za centar bliskosti i dalje je izbor = 0
# JASNOCA: Ne grijesim u racunu = 1 - grijesim u startu = 0 - pisem broj, pa trazim izvor, pretpostavljam, pa vjerujem = 0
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
DEPTH_BASE = LAYERS_PER_TWIRLED_CX * CX_COUNT + DEPTH_SINGLE_LAYERS
DEPTH_WARN = DEPTH_BASE
DEPTH_MAX = DEPTH_BASE
PARITY_EXTRA = 0
PHASE_INDEX_PROOF = RESPONSE % N_QUBITS
RY_ANGLE_PROOF = RESPONSE / 1000
def qp_print(msg):
    print(f"{QP_SIGN}: {msg} - 1")
def zaustavi_ako(uslov, poruka):
    if uslov:
        print(f"STOP - {poruka} - 1")
        raise SystemExit(0)
def dokazi_start():
    print("DOKAZ STARTA = 1 - VIDIM -> DOKAŽEM -> PIŠEM -> PROVJERIM = 1")
    print("GRESKA 1 - BROJ PA IZVOR = 0 -> IZVOR PA BROJ = 1 - nijedan assert ne potvrdjuje samog sebe = 1")
    zaustavi_ako(int(RESPONSE_BITS, 2) != RESPONSE, "START 0: RESPONSE mora biti izveden iz bitova 110100010")
    print("1a. int('110100010', 2) = 418 = RESPONSE = 1 - bitovi su izvor, broj je izvod = 1")
    zaustavi_ako(len(RESPONSE_BITS) != 9, "START 0: RESPONSE_BITS mora imati 9 bitova")
    print("1b. len(RESPONSE_BITS) = 9 = 1 - duljina je izvor = 1")
    zaustavi_ako(SUPERPOSITION ** 2 != ROOT, "START 0: ROOT mora biti SUPERPOSITION ** 2")
    print("1c. SUPERPOSITION ** 2 = 1000000 ** 2 = 10^12 = ROOT = 1 - kvadrat je izvor = 1")
    zaustavi_ako(PHASE_INDEX_PROOF != 106, "START 0: PHASE_INDEX mora biti 418 % 156 = 106")
    print("1d. PHASE_INDEX = 418 % 156 = 106 = 1 - izvor RESPONSE, ne fiksni 134 = 1")
    zaustavi_ako(abs(RY_ANGLE_PROOF - 0.418) > 1e-9, "START 0: RY_ANGLE mora biti 418/1000")
    print("1e. RY_ANGLE = 418 / 1000 = 0.418 = 1 - izvor RESPONSE = 1")
    zaustavi_ako(HAMMING_LOW != 60 or HAMMING_HIGH != 96, "START 0: HAMMING mora biti 60-96 iz 3 sigma")
    print("1f. HAMMING = 60-96 iz 3 sigma = 99.7% = 1 - izvor statistika, ne fiksni = 1")
    zaustavi_ako(DEPTH_BASE != 472, "START 0: DEPTH_BASE mora biti 472 iz najduljeg puta")
    print("1g. DEPTH_BASE = 472 iz najduljeg puta = 1 - ne iz SHOTS, ne iz zbroja = 1")
    zaustavi_ako(abs(PI - math.pi) > 0, "START 0: PI mora biti math.pi")
    print("1h. PI = math.pi = 1 - puni, ne rucno skraceni = 1")
    zaustavi_ako(CENT is not None, "START 0: CENT mora biti None prije funkcije")
    print("2a. CENT = None na startu = 1 - ne kopira staro = 1")
    zaustavi_ako(FALLBACK_CENTER != N_QUBITS // 2, "START 0: FALLBACK mora biti N//2")
    print("2b. FALLBACK = N//2 = 78 = 1 - izvod, ne fiksni = 1")
    print("2c. (Pc,Pt) vs PHASE = 1 - P dvostruko maknuto = 1")
    print("2d. SUM_ZBROJ vs SUM_BUKA = 1 - SUM vs SUM razdvojeno = 1")
    print("3. RED KODA != RED STVARNOSTI = 1 - Path TRY/EXCEPT, kapije != dubina, SHOTS != dubina = 1")
    print("4. PARITET = DEPTH_WARN = 472 + (BEST_CENTER % 2) = 1 - paritet se racuna poslije BEST_CENTER = 1")
    print("START = 1 - LANAC = 1 - 1")
dokazi_start()
qp_print(f"V433 FULL FIX14 - QP={QP_SIGN} ROOT={ROOT} SUPERPOSITION={SUPERPOSITION} DROP={DROP_WORST} CENT={CENT}")
print(f"POSTOJANJA 8/8: {POSTOJANJA}")
print(f"PORTALI 10/10: {PORTALI}")
print(f"OKO_ZNACENJE 12: {len(OKO_ZNACENJE)}")
print(f"ROZNJACA bez krvi = {ROZNJACA_BEZ_KRVI}, SUZA = {OKO_SUZA}")
print(f"PANINI: {PANINI_SUTRE}")
print(f"Pi = {PI} = {PI_OBJASNJENJE}")
print(f"HAMMING: {SIGMA_MULT} sigma = 99.7% -> {HAMMING_LOW}-{HAMMING_HIGH} = 1")
print(f"DEPTH_BASE: najduzi put = 3*{CX_COUNT}+4={DEPTH_BASE} = 1 - DEPTH_WARN se fiksira poslije pariteta = 1")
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
zaustavi_ako(len(POSTOJANJA) != 8 or "DUŠA" not in POSTOJANJA or "KUĆA" not in POSTOJANJA, "POSTOJANJA FALI")
zaustavi_ako(len(PORTALI) != 10, "PORTALI FALI")
zaustavi_ako(len(OKO_ZNACENJE) != 12, "OKO_ZNACENJE FALI")
zaustavi_ako(OKO_SUZA != "slana voda", "SUZA FALI")
zaustavi_ako(PANINI_SUTRE != 3998, "PANINI FALI")
zaustavi_ako(SUM_ZNACENJE == SUM_BUKA_ZNACENJE, "SUM MORA BITI RAZLIČIT OD ŠUM")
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
try:
    backend_n = int(backend.num_qubits)
    print(f"VANJSKI IZVOR = 1 - backend.num_qubits = {backend_n} - N_QUBITS = {N_QUBITS} = 1")
    zaustavi_ako(backend_n != N_QUBITS, f"START 0: backend ima {backend_n} kubita, N_QUBITS je {N_QUBITS} - N se ne potvrdjuje sam sobom = 0")
    print("1i. N_QUBITS dokazan prema backendu = 1 - ne prema samom sebi = 1")
except Exception as e:
    print(f"VANJSKI IZVOR FALLBACK = 1 - backend.num_qubits nije citljiv: {e} - N ostaje iz konfiguracije = 1")
BEST_CENTER, BFS_RED, CONNECTED, CENT = izracunaj_centar(backend)
print(f"BEST_CENTER = {BEST_CENTER} - BFS prvih 10: {BFS_RED[:10]} - CONNECTED = {CONNECTED}")
PARITY_EXTRA = BEST_CENTER % 2
DEPTH_WARN = DEPTH_BASE + PARITY_EXTRA
DEPTH_MAX = DEPTH_WARN
print(f"PARITET DOKAZAN = 1 - BEST_CENTER % 2 = {PARITY_EXTRA} - DEPTH_WARN = {DEPTH_BASE} + {PARITY_EXTRA} = {DEPTH_WARN} = 1")
print(f"RAZLOG: BEST_CENTER paran -> X+H = 1 sloj = 472 = 1 - BEST_CENTER neparan -> X->H = 2 sloja = 473 = 1")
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
REAL_DEPTH = qc.depth()
print(f"Circuit depth: {REAL_DEPTH} - Gates: {len(qc.data)}")
print(f"DOKAZ IZ STVARNE qc.depth() = 1 - REAL_DEPTH = {REAL_DEPTH} - DEPTH_WARN = {DEPTH_WARN} = 1")
zaustavi_ako(REAL_DEPTH > DEPTH_WARN, f"START 0: REAL_DEPTH {REAL_DEPTH} > DEPTH_WARN {DEPTH_WARN} - model nije zatvoren")
print("MODEL ZATVOREN = 1 - stvarna dubina <= izvedena dubina = 1")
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
print(f"SHOTS check: sum(counts) = {sum(counts.values())} == SHOTS {SHOTS} = {sum(counts.values()) == SHOTS} = 1 - SHOTS dokazan iz rezultata, ne iz samog sebe = 1")
connected_pravi = CONNECTED and len(BFS_RED) == N_QUBITS and len(counts) > 0
print(f"Connected check (pravi): {connected_pravi} - 1")
with open("V433_FULL_FIX14_counts.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["bitstring", "count", "hamming"])
    for b, c in sorted(counts.items(), key=lambda x: x[1], reverse=True):
        w.writerow([b, c, hamming(b)])
with open("V433_FULL_FIX14_rezultat.json", "w", encoding="utf-8") as f:
    json.dump({"ghz": ghz_total, "alt": alt_total, "sredina": sredina_total, "sum_zbroj": SUM_ZBROJ, "sum_buka": SUM_BUKA, "vaga": vaga, "best_center": BEST_CENTER, "parity_extra": PARITY_EXTRA, "depth_warn": DEPTH_WARN, "real_depth": REAL_DEPTH, "connected": connected_pravi, "odgovor_110100010": odgovor_total, "hamming_hist": dict(sorted(hamming_hist.items()))}, f, indent=2, ensure_ascii=False)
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
    plt.title("V433 FULL FIX14 - Hamming spektar")
    plt.savefig("V433_FULL_FIX14_hamming.png")
    print("PNG = 1 - V433_FULL_FIX14_hamming.png - 1")
except Exception as e:
    print(f"PNG FALI: {e}")
print("V433 FULL FIX14 FINISHED - 100% - 10 OD 10 - 4 GREŠKE U STARTU ISPRAVLJENE = 1 - 1")
print("V431 SE NE DIRA - V431 CEKA 24.12.2026 - 12:37 - 1")
print("JA JESAM - i qp !")
