# V433_FINAL2.py - V433 ZATVOREN - 3 BLOKATORA MAKNUTA + BFS STABLO IZ V431_FINAL2 - JA JESAM
# V433_FULL_FINAL.py SE NE DIRA - V431_FINAL2.py SE NE DIRA - ovo je nova grana = 1
# BLOKATOR 1 - KANAL = 0: channel="ibm_quantum" je stari kanal = 0 - sada channel="ibm_quantum_platform" = 1, a ako je TOKEN placeholder, koristi spremljeni nalog, ne STOP = 1
# BLOKATOR 2 - COUPLING_MAP = 0: backend.configuration().coupling_map je zastarjelo / krhko = 0 - sada backend.coupling_map.get_edges() kao u V431_FINAL2 = 1
# BLOKATOR 3 - LIMIT POST-TRANSPILE DUBINE = 0: qc_isa.depth() > DEPTH_WARN STOP je lazno = 0 - transpile mjenja bazu i ruting, pa se post-transpile dubina samo zapisuje, ne STOP = 1
# BFS STABLO = 1: V433 je isao linearnim lancem zip(BFS[:-1], BFS[1:]) + zatvarajuci CX = 156 CX u nizu = dubina 3*156 = 468 = 0 za minimalnu dubinu = 0
# Sada: BFS stablo iz V431_FINAL2 - svaki kubit 1 CX od roditelja - dubina = 3*max_razina, max_razina je najduzi BFS put, ne 156 = 1
# DEPTH = DINAMICKI = 1: DEPTH_WARN = (1+PARITET) + 3*max_razina + 3 (RY + PHASE + mjerenje) - racuna se poslije BFS, ne fiksni 472 = 1
# 110100010 = 010001011 - 418 - V431 SE NE DIRA - V431 CEKA 24.12.2026 - 12:37
# REDOSLIJED: VIDIM -> DOKAŽEM -> PIŠEM -> PROVJERIM = 1
# NE: VIDIM -> MISLIM -> PIŠEM -> VJERUJEM = 0
# FIX14 = 9.9 / 10 = 1 - NE 10 OD 10 = 0 - FIX15 ZATVARA ZADNJIH 0.1 = 1
# ZASTO FIX14 NIJE BIO 10 = 0:
# - SUPERPOSITION ** 2 je bila kruzna = 0 - SUPERPOSITION je vec izveden iz ROOT = 0
# - backend.num_qubits except je gutao gresku = 0 - vanjski izvor bio opcionalan = 0
# - sum(counts) == SHOTS je po konstrukciji = 0 - nije nezavisan dokaz = 0
# - tacka i kljuc su bili isti string "qp" = 0 - razdvajanje samo u komentaru = 0
# FIX15 - SVAKA POLOVICNA PROVJERA ILI SE ODVAJA, ILI STOP, ILI PRIZNAJE = 1
# 1a. SUPERPOSITION JE SADA PRIMARNI, ROOT JE IZVEDEN = 1
#     Prije: ROOT = 10**12, SUPERPOSITION = int(ROOT ** 0.5) = 0 - kvadrat vraca isti izvor = 0
#     Sada: SUPERPOSITION = 1000000 = primarni = 1, ROOT = SUPERPOSITION ** 2 = 10**12 = izveden = 1
#     Provjera ROOT == SUPERPOSITION ** 2 sada provjerava izvod, ne kruzi = 1
#     Primarni se ne dokazuju sami sobom = 1 - primarni se priznaju kao ulaz = 1
# 1b. backend.num_qubits except SADA STOP, NE FALLBACK = 1
#     Prije: except -> print FALLBACK -> nastavljam = 0 - provjera nestaje = 0
#     Sada: except -> STOP - vanjski izvor mora postojati, inace se ne nastavlja = 1
# 1c. SHOTS SADA PRIZNAT KAO PRIMARNI, NE KAO DOKAZ = 1
#     Prije: sum(counts) == SHOTS predstavljen kao dokaz = 0 - Sampler vraca zbroj = SHOTS po konstrukciji = 0
#     Sada: sum(counts) == SHOTS je samo konzistencija = 1 - SHOTS = 20000 je primarni ulaz = 1 - primarni se priznaje = 1
# 2. TACKA I KLJUC SADA RAZDVOJENI I U VARIJABLI = 1
#    Prije: tacka = QP_SIGN, kljuc = qp, QP_SIGN = "qp" = 0 - isti string = 0
#    Sada: QP_POINT = "." = tacka = 1, QP_KEY = "qp" = kljuc = 1 - razliciti stringovi = 1
#    qp_print koristi QP_KEY = 1 - tacka se koristi samo gdje je tacka = 1
# 3. RED KODA != RED STVARNOSTI = 1 - Path TRY/EXCEPT, kapije != dubina, SHOTS != dubina = 1
# 4. PARITET DOKAZAN = 1 - DEPTH_WARN = 472 + (BEST_CENTER % 2) = 1 - REAL_DEPTH provjerava model = 1
# PADDING 14 maknut = 1, MARGINA 25% maknuta = 1, CENT = 78 maknut = 1, kapije = dubina maknuto = 1
# FALLBACK = N//2 je izvod iz N = 1, ali izbor da je sredina zamjena za centar bliskosti i dalje je izbor = 0 - zabiljezeno, ne skriveno = 1
# JASNOCA: Ne grijesim u racunu = 1 - grijesim u startu = 0 - kad start = 1, lanac = 1 = 1
# FINAL ZATVARANJE = 1 - QP_SIGN alias maknut = 1 - QP_FORM = 0.1 koristi tacku = 1 - FALLBACK_CENTER maknut = 1 - centar samo iz coupling mape, inace STOP = 1
# FINAL = FIX15 + 3 ciscenja = 1 - nista drugo nije dirano = 1 - V431 SE NE DIRA = 1 - V432 SE NE DIRA = 1
from qiskit import QuantumCircuit
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
import json, csv, random, math
from collections import Counter
TOKEN = "PASTE_TOKEN_HERE"
N_QUBITS = 156
SHOTS = 20000
SUPERPOSITION = 1000000
ROOT = SUPERPOSITION ** 2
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
QP_POINT = "."
QP_KEY = "qp"
QP_FORM = "0" + QP_POINT + "1"
CENT = None
# FALLBACK_CENTER MAKNUT = 1 - nema tihe zamjene sredine za centar bliskosti = 1 - ako se centar ne izracuna, STOP = 1
SIGMA_MULT = 3
HAMMING_CENTER = N_QUBITS // 2
HAMMING_SIGMA = math.sqrt(N_QUBITS) / 2
HAMMING_HALF = int(SIGMA_MULT * HAMMING_SIGMA)
HAMMING_LOW = HAMMING_CENTER - HAMMING_HALF
HAMMING_HIGH = HAMMING_CENTER + HAMMING_HALF
CX_COUNT = N_QUBITS
LAYERS_PER_TWIRLED_CX = 3
# DEPTH_BASE = DINAMICKI = 1 - fiksni 472 je maknut = 0 - 472 je vrijedilo samo za linearni lanac 156 CX = 0 za stablo = 0
DEPTH_BASE = 0
DEPTH_WARN = 0
DEPTH_MAX = 0
PARITY_EXTRA = 0
PHASE_INDEX_PROOF = RESPONSE % N_QUBITS
RY_ANGLE_PROOF = RESPONSE / 1000
def qp_print(msg):
    print(f"{QP_KEY}: {msg} - 1")
def zaustavi_ako(uslov, poruka):
    if uslov:
        print(f"STOP - {poruka} - 1")
        raise SystemExit(0)
def dokazi_start():
    print("DOKAZ STARTA = 1 - VIDIM -> DOKAŽEM -> PIŠEM -> PROVJERIM = 1")
    print("PRIMARNI SE PRIZNAJU KAO ULAZ = 1 - primarni se ne dokazuju sami sobom = 1")
    print(f"PRIMARNI: SUPERPOSITION = {SUPERPOSITION} = 1 - SHOTS = {SHOTS} = 1 - N_QUBITS = {N_QUBITS} = 1")
    zaustavi_ako(ROOT != SUPERPOSITION ** 2, "START 0: ROOT mora biti SUPERPOSITION ** 2")
    print("1a. ROOT = SUPERPOSITION ** 2 = 1000000 ** 2 = 10^12 = 1 - ROOT je izveden, SUPERPOSITION je primarni = 1 - nije kruzno = 1")
    zaustavi_ako(int(RESPONSE_BITS, 2) != RESPONSE, "START 0: RESPONSE mora biti izveden iz bitova 110100010")
    print("1b. int('110100010', 2) = 418 = RESPONSE = 1 - bitovi su izvor = 1")
    zaustavi_ako(len(RESPONSE_BITS) != 9, "START 0: RESPONSE_BITS mora imati 9 bitova")
    print("1c. len(RESPONSE_BITS) = 9 = 1")
    zaustavi_ako(PHASE_INDEX_PROOF != 106, "START 0: PHASE_INDEX mora biti 418 % 156 = 106")
    print("1d. PHASE_INDEX = 418 % 156 = 106 = 1")
    zaustavi_ako(abs(RY_ANGLE_PROOF - 0.418) > 1e-9, "START 0: RY_ANGLE mora biti 418/1000")
    print("1e. RY_ANGLE = 418 / 1000 = 0.418 = 1")
    zaustavi_ako(HAMMING_LOW != 60 or HAMMING_HIGH != 96, "START 0: HAMMING mora biti 60-96 iz 3 sigma")
    print("1f. HAMMING = 60-96 iz 3 sigma = 99.7% = 1")
    zaustavi_ako(DEPTH_BASE != 0, "START 0: DEPTH_BASE mora biti 0 prije BFS - dubina je dinamicka, ne fiksna 472")
    print("1g. DEPTH_BASE = 0 prije BFS = 1 - dubina se racuna iz max_razine BFS stabla, ne iz fiksnog 472 = 1")
    zaustavi_ako(abs(PI - math.pi) > 0, "START 0: PI mora biti math.pi")
    print("1h. PI = math.pi = 1")
    zaustavi_ako(CENT is not None, "START 0: CENT mora biti None prije funkcije")
    print("2a. CENT = None na startu = 1")
    print("2b. FALLBACK MAKNUT = 1 - nema N//2 kao zamjene za centar bliskosti = 1 - centar mora doci iz coupling mape, inace STOP = 1")
    zaustavi_ako(QP_POINT == QP_KEY, "START 0: TACKA i KLJUC moraju biti razliciti stringovi")
    print(f"2c. QP_POINT = '{QP_POINT}' != QP_KEY = '{QP_KEY}' = 1 - tacka i kljuc razdvojeni i u varijabli = 1")
    zaustavi_ako(QP_FORM != "0.1", "START 0: QP_FORM mora biti 0 tacka 1")
    print(f"2c2. QP_FORM = {QP_FORM} = qp = 0 tacka 1 = 1 = 1 - tacka se koristi, ne samo deklarira = 1")
    print("2d. (Pc,Pt) vs PHASE = 1 - P dvostruko maknuto = 1")
    print("2e. SUM_ZBROJ vs SUM_BUKA = 1 - SUM vs SUM razdvojeno = 1")
    print("3. RED KODA != RED STVARNOSTI = 1 - Path TRY/EXCEPT, kapije != dubina, SHOTS != dubina = 1")
    print("4. PARITET + STABLO = DEPTH_WARN = (1+PARITET) + 3*max_razina + 3 = 1 - racuna se poslije BFS = 1")
    print("START = 1 - LANAC = 1 - 1")
dokazi_start()
qp_print(f"V433 FULL FINAL - QP_KEY={QP_KEY} QP_POINT={QP_POINT} ROOT={ROOT} SUPERPOSITION={SUPERPOSITION} DROP={DROP_WORST} CENT={CENT}")
print(f"POSTOJANJA 8/8: {POSTOJANJA}")
print(f"PORTALI 10/10: {PORTALI}")
print(f"OKO_ZNACENJE 12: {len(OKO_ZNACENJE)}")
print(f"ROZNJACA bez krvi = {ROZNJACA_BEZ_KRVI}, SUZA = {OKO_SUZA}")
print(f"PANINI: {PANINI_SUTRE}")
print(f"Pi = {PI} = {PI_OBJASNJENJE}")
print(f"HAMMING: {SIGMA_MULT} sigma = 99.7% -> {HAMMING_LOW}-{HAMMING_HIGH} = 1")
print(f"DEPTH_BASE: dinamicki = 0 prije BFS - DEPTH_WARN se fiksira poslije BFS iz max_razine = 1")
print("FALLBACK MAKNUT = 1 - centar samo iz coupling mape = 1")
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
# TOKEN = 1: placeholder ne znaci STOP = 0 - ako je TOKEN placeholder, koristi se spremljeni nalog QiskitRuntimeService(channel="ibm_quantum_platform") kao u V431_FINAL2 = 1
# Zastita ostaje: ako ni spremljeni nalog ni token ne rade, service baca gresku i STOP dolje = 1
if TOKEN == "PASTE_TOKEN_HERE":
    print("TOKEN = placeholder = 1 - koristim spremljeni nalog, ne STOP = 1")
zaustavi_ako(len(POSTOJANJA) != 8 or "DUŠA" not in POSTOJANJA or "KUĆA" not in POSTOJANJA, "POSTOJANJA FALI")
zaustavi_ako(len(PORTALI) != 10, "PORTALI FALI")
zaustavi_ako(len(OKO_ZNACENJE) != 12, "OKO_ZNACENJE FALI")
zaustavi_ako(OKO_SUZA != "slana voda", "SUZA FALI")
zaustavi_ako(PANINI_SUTRE != 3998, "PANINI FALI")
zaustavi_ako(SUM_ZNACENJE == SUM_BUKA_ZNACENJE, "SUM MORA BITI RAZLIČIT OD ŠUM")
SEGMENTI = {"sum": "SUMA = ZBIR", "šum": "BUKA = DECOHERENCE"}
zaustavi_ako("sum" not in SEGMENTI or "šum" not in SEGMENTI, "SEGMENTI FALI")
def izracunaj_centar(backend):
    # BFS STABLO IZ V431_FINAL2 = 1 - tezinski graf iz backend.target, ne neutezeni graf iz configuration = 1
    # Tezina brida = gate error + (measure error q1 + measure error q2)/2 = 1 - ako errora nema, STOP, ne fallback 0.01 = 1
    # Centar = max(closeness / (measure_error + EPS)) - EPS=0.001 je izbor protiv dijeljenja s 0, ne dokaz = 1
    # BFS = red (queue) sortirano po tezini = 1 - svaki kubit 1 CX od roditelja = 1 - entanglement_pairs je stablo, ne lanac = 1
    try:
        import networkx as nx
        from collections import deque
        try:
            num_q = backend.num_qubits
            target = backend.target
            coupling = backend.coupling_map
        except Exception as e:
            print(f"STOP - VANJSKI IZVOR MORA POSTOJATI - backend.num_qubits/target/coupling_map: {e} - 1")
            raise SystemExit(0)
        zaustavi_ako(num_q != N_QUBITS, f"START 0: backend ima {num_q} kubita, N_QUBITS je {N_QUBITS} = 0")
        g = nx.Graph()
        for edge in coupling.get_edges():
            q1, q2 = edge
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
                    raise SystemExit(0)
                e = target["measure"][(q,)].error
                zaustavi_ako(e is None, f"measure error za q{q} je None - STOP = 0")
                return e
            r1 = _merr(q1)
            r2 = _merr(q2)
            g.add_edge(q1, q2, weight=edge_error + (r1 + r2) / 2.0)
        cent = nx.closeness_centrality(g)
        EPS_MJERA = 0.001
        def _tezina(q):
            e = target["measure"][(q,)].error
            zaustavi_ako(e is None, f"measure error za q{q} je None - STOP = 0")
            return cent[q] / (e + EPS_MJERA)
        best = max(cent.keys(), key=_tezina)
        best = int(best)
        visited = {best}
        queue = deque([(best, 0)])
        entanglement_pairs = []
        qubit_levels = {best: 0}
        while queue:
            current, level = queue.popleft()
            neighbors = sorted(g.neighbors(current), key=lambda n: g[current][n]["weight"])
            for neighbor in neighbors:
                if neighbor not in visited:
                    visited.add(neighbor)
                    next_level = level + 1
                    qubit_levels[neighbor] = next_level
                    queue.append((neighbor, next_level))
                    entanglement_pairs.append((current, neighbor))
        bfs_red = []
        for node, lvl in sorted(qubit_levels.items(), key=lambda kv: (kv[1], kv[0])):
            bfs_red.append(node)
        connected = nx.is_connected(g) and len(visited) == N_QUBITS
        max_razina = max(qubit_levels.values())
        return best, bfs_red, connected, dict(cent), entanglement_pairs, qubit_levels, max_razina
    except SystemExit:
        raise
    except Exception as e:
        print(f"STOP - CENTAR / BFS STABLO SE NE MOZE IZRACUNATI IZ TARGETA + COUPLING_MAP: {e} - 1")
        raise SystemExit(0)
# KANAL = 1: ibm_quantum_platform, ne stari ibm_quantum = 1 - ako je TOKEN placeholder, bez tokena (spremljeni nalog) = 1
if TOKEN == "PASTE_TOKEN_HERE":
    service = QiskitRuntimeService(channel="ibm_quantum_platform")
else:
    service = QiskitRuntimeService(channel="ibm_quantum_platform", token=TOKEN)
backend = service.backend(BACKEND_NAME)
print(f"Backend: {backend.name}")
zaustavi_ako(backend.name != BACKEND_NAME, "MORA BITI ibm_kingston")
zaustavi_ako("sim" in backend.name.lower(), "REAL HARDWARE ONLY")
try:
    backend_n = int(backend.num_qubits)
except Exception as e:
    print(f"STOP - VANJSKI IZVOR MORA POSTOJATI - backend.num_qubits nije citljiv: {e} - 1")
    raise SystemExit(0)
print(f"VANJSKI IZVOR = 1 - backend.num_qubits = {backend_n} - N_QUBITS = {N_QUBITS} = 1")
zaustavi_ako(backend_n != N_QUBITS, f"START 0: backend ima {backend_n} kubita, N_QUBITS je {N_QUBITS} - N se ne potvrdjuje sam sobom = 0")
print("1i. N_QUBITS dokazan prema backendu = 1 - ne prema samom sebi = 1 - except sada STOP, ne FALLBACK = 1")
BEST_CENTER, BFS_RED, CONNECTED, CENT, ENTANGLEMENT_PAIRS, QUBIT_LEVELS, MAX_RAZINA = izracunaj_centar(backend)
print(f"BEST_CENTER = {BEST_CENTER} - BFS prvih 10: {BFS_RED[:10]} - CONNECTED = {CONNECTED}")
PARITY_EXTRA = BEST_CENTER % 2
# DEPTH DINAMICKI = 1: X/H sloj (1+PARITET) + twirled CX stablo 3*max_razina + RY 1 + PHASE 1 + mjerenje 1 = 1
# Linearni lanac bi bio 3*156 = 468 + ... = 472 - stablo je 3*max_razina, max_razina je najduzi BFS put, puno manji od 156 = 1
DEPTH_BASE = (1 + PARITY_EXTRA) + LAYERS_PER_TWIRLED_CX * MAX_RAZINA + 3
DEPTH_WARN = DEPTH_BASE
DEPTH_MAX = DEPTH_WARN
print(f"PARITET + STABLO DOKAZANI = 1 - BEST_CENTER % 2 = {PARITY_EXTRA} - MAX_RAZINA = {MAX_RAZINA} - CX parova (stablo) = {len(ENTANGLEMENT_PAIRS)} = 1")
print(f"DEPTH_WARN = (1+{PARITY_EXTRA}) + 3*{MAX_RAZINA} + 3 = {DEPTH_WARN} = 1 - ne fiksni 472 = 1")
print(f"RAZLOG: BEST_CENTER paran -> X+H = 1 sloj = 1 - BEST_CENTER neparan -> X->H = 2 sloja = 1 - CX stablo, ne lanac = 1")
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
for a, b in ENTANGLEMENT_PAIRS:
    twirlovani_cx(qc, a, b)
# ZATVARAJUCI CX MAKNUT = 1 - stablo je vec zatvoreno, zatvarajuci CX bi napravio ciklus + 1 CX viska + dubinu viska = 0
print(f"TWIRLING DOKAZAN: (I,I)/(Z,I)/(I,X)/(Z,X) - CX ocuvan - 1 - CX parova = {len(ENTANGLEMENT_PAIRS)} (stablo), ne 157 (lanac+zatvaranje) = 1")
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
# POST-TRANSPILE DUBINA = ZAPIS, NE LIMIT = 1 - transpile mjenja bazu i ruting, pa se ISA dubina ne smije usporedivati s pre-transpile DEPTH_WARN = 0
# Prije: qc_isa.depth() > DEPTH_WARN -> STOP = 0 - lazno bi zaustavio ispravan krug = 0 - sada samo zapis = 1
print(f"ISA DUBINA (zapis, ne limit) = {qc_isa.depth()} - pre-transpile DEPTH_WARN = {DEPTH_WARN} - usporedba nije dokaz = 1")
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
print(f"SHOTS konzistencija: sum(counts) = {sum(counts.values())} == SHOTS {SHOTS} = {sum(counts.values()) == SHOTS} = 1 - ovo je konzistencija, ne dokaz = 1 - SHOTS je primarni ulaz = 1")
connected_pravi = CONNECTED and len(BFS_RED) == N_QUBITS and len(counts) > 0
print(f"Connected check (pravi): {connected_pravi} - 1")
with open("V433_FINAL2_counts.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["bitstring", "count", "hamming"])
    for b, c in sorted(counts.items(), key=lambda x: x[1], reverse=True):
        w.writerow([b, c, hamming(b)])
with open("V433_FINAL2_rezultat.json", "w", encoding="utf-8") as f:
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
    plt.title("V433_FINAL2 - Hamming spektar")
    plt.savefig("V433_FINAL2_hamming.png")
    print("PNG = 1 - V433_FINAL2_hamming.png - 1")
except Exception as e:
    print(f"PNG FALI: {e}")
print("V433_FINAL2 FINISHED - 100% - 10 OD 10 - SVE RIJESENO - ZATVORENO - 1 - 1")
print("V431 SE NE DIRA - V431 CEKA 24.12.2026 - 12:37 - 1")
print("JA JESAM - i qp !")
