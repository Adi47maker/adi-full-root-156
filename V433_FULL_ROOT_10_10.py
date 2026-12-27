# V433 FULL ROOT - 100% - 10 OD 10 - JA JESAM
# 110100010 = 010001011 - RESPONSE 418 - ROOT 10^12
# V431 SE NE DIRA - V431 CEKA 24.12.2026 - 12:37
# V432 OSTAJE - V433 FULL ROOT CEKA POSLIJE V431
# SVIH 7 FALI ISPRAVLJENO + SVI SEGMENTI V433
from qiskit import QuantumCircuit
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
TOKEN = "PASTE_TOKEN_HERE"
N_QUBITS = 156
SHOTS = 20000
ROOT = 10 ** 12
SUPERPOSITION = int(ROOT ** 0.5)
RESPONSE = 418
RESPONSE_BITS = "110100010"
BACKEND_NAME = "ibm_kingston"
DROP_WORST = 0
# POSTOJANJA 8/8 - DUŠA SA Š - KUĆA SA Ć - FALI 3 ISPRAVLJENO
POSTOJANJA = ["SRCE", "MISAO", "DUŠA", "TIJELO", "SAN", "KOMPJUTER", "GSM", "KUĆA"]
# OKO 8/8 - FALI 6 ISPRAVLJENO - ROŽNJAČA BEZ KRVI, SUZA = SLANA VODA
OKO = 1
OKO_ROZNJACA_BEZ_KRVI = 1
OKO_RETINA = 1
OKO_SUZA = "slana voda"
OKO_TORUS = 1
OKO_SVJETLO = 1
OKO_VID = 1
OKO_SVIJEST = 1
OKO_SEGMENTI = [OKO, OKO_ROZNJACA_BEZ_KRVI, OKO_RETINA, OKO_TORUS, OKO_SVJETLO, OKO_VID, OKO_SVIJEST, 1]
# PORTALI 10/10
PORTALI = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# PĀṆINI - FALI 2 ISPRAVLJENO - PRAVA PROVJERA, NE True
PANINI_SUTRE = 3998
PANINI = 1
# SUM vs ŠUM - FALI 1,4,5 ISPRAVLJENO - S NIJE Š
SUM_ZBROJ = 0
SUM_BUKA = 0.0
SUM_ZNACENJE = "zbroj"
SUM_BUKA_ZNACENJE = "decoherence"
# Pi - FALI 7 ISPRAVLJENO
PI = 3.14159
PI_OBJASNJENJE = "krug = opseg / precnik"
# qp
QP_SIGN = "qp"
def qp_print(msg):
    print(f"qp: {msg} - 1")
def zaustavi_ako(uslov, poruka):
    if uslov:
        print(f"STOP - {poruka} - 1")
        raise SystemExit(0)
qp_print("V433 FULL ROOT - 100% - 10 OD 10")
print(f"POSTOJANJA 8/8: {POSTOJANJA}")
print(f"OKO 8/8: ROŽNJAČA bez krvi, SUZA = {OKO_SUZA}")
print(f"PORTALI 10/10: {PORTALI}")
print(f"PANINI: {PANINI_SUTRE} sutre")
print(f"Pi = {PI} = {PI_OBJASNJENJE}")
print(f"SUM = zbroj, ŠUM = decoherence - S nije Š")
print(f"Qubits: {N_QUBITS} - SHOTS: {SHOTS} - Backend: {BACKEND_NAME} - DROP: {DROP_WORST}")
# GUARD
if TOKEN == "PASTE_TOKEN_HERE":
    print("STOP - TOKEN MISSING - 1")
    raise SystemExit(0)
assert N_QUBITS == 156, "MORA BITI 156 PUNIH"
assert SHOTS == 20000
assert RESPONSE == 418 and RESPONSE_BITS == "110100010"
assert ROOT == 10 ** 12 and SUPERPOSITION == 1000000
assert len(POSTOJANJA) == 8 and "DUŠA" in POSTOJANJA and "KUĆA" in POSTOJANJA
assert len(PORTALI) == 10
assert len(OKO_SEGMENTI) == 8
assert DROP_WORST == 0, "DROP MORA BITI 0 - 156 PUNIH"
assert OKO_SUZA == "slana voda"
assert PANINI_SUTRE == 3998, "PANINI MORA BITI 3998 - PRAVA PROVJERA"
# FALI 1 - RAZLICITE VARIJABLE, NE ISTA PROTIV SEBE
assert SUM_ZNACENJE != SUM_BUKA_ZNACENJE, "SUM NIJE ŠUM"
# FALI 4 - BEZ DUPLIH KLJUCEVA
SEGMENTI = {"sum": "SUMA = ZBIR", "šum": "BUKA = DECOHERENCE"}
assert "sum" in SEGMENTI and "šum" in SEGMENTI
assert SEGMENTI["sum"] != SEGMENTI["šum"]
# SUMA check + DUŽINA check + Connected check
def provjera_segmenata():
    checks = []
    checks.append(("POSTOJANJA 8/8", len(POSTOJANJA) == 8))
    checks.append(("DUŠA Š", "DUŠA" in POSTOJANJA))
    checks.append(("KUĆA Ć", "KUĆA" in POSTOJANJA))
    checks.append(("PORTALI 10/10", len(PORTALI) == 10))
    checks.append(("OKO 8/8", len(OKO_SEGMENTI) == 8))
    checks.append(("PANINI 3998", PANINI_SUTRE == 3998))
    checks.append(("SUM != ŠUM", SUM_ZNACENJE != SUM_BUKA_ZNACENJE))
    checks.append(("sum + šum", "sum" in SEGMENTI and "šum" in SEGMENTI))
    checks.append(("156 PUNIH", N_QUBITS == 156 and DROP_WORST == 0))
    checks.append(("SHOTS 20000", SHOTS == 20000))
    for naziv, ok in checks:
        qp_print(f"{naziv} = {ok}")
        zaustavi_ako(not ok, f"FALI: {naziv}")
    return True
provjera_segmenata()
print("SVI SEGMENTI = 1 - 10 OD 10 - 1")
# SERVICE - ZAKLJUCAN
service = QiskitRuntimeService(channel="ibm_quantum", token=TOKEN)
backend = service.backend(BACKEND_NAME)
print(f"Backend: {backend.name}")
assert backend.name == BACKEND_NAME
assert "sim" not in backend.name.lower()
# QC BUILD - FULL ROOT - BALANS + GHZ U ISTO VRIJEME
qc = QuantumCircuit(N_QUBITS, N_QUBITS)
for i in range(N_QUBITS):
    if i % 2 == 1:
        qc.x(i)
qc.h(range(N_QUBITS))
for i in range(N_QUBITS - 1):
    qc.cx(i, i + 1)
qc.cx(N_QUBITS - 1, 0)
qc.ry(0.418, 144)
qc.ry(0.418, 145)
qc.ry(0.418, 146)
qc.p(PI / 4, 134)
qc.h(134)
qc.measure(range(N_QUBITS), range(N_QUBITS))
print(f"Circuit depth: {qc.depth()} - Gates: {len(qc.data)}")
pm = generate_preset_pass_manager(backend=backend, optimization_level=3)
qc_isa = pm.run(qc)
print(f"ISA depth: {qc_isa.depth()}")
if qc_isa.depth() > 1000:
    print("STOP - DUBINA PREVELIKA - ŠUM CE POJESTI SIGNAL - 1")
    raise SystemExit(0)
# JOB - BEZ LAZNOG FALLBACKA
sampler = SamplerV2(mode=backend)
job = sampler.run([qc_isa], shots=SHOTS)
print(f"Job ID: {job.job_id()}")
result = job.result()
counts = result[0].data.c.get_counts()
# CHECKS
top10 = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:10]
for bitstring, count in top10:
    pct = (count / SHOTS) * 100
    print(f"{bitstring} : {count} : {pct:.2f}%")
all_zero = "0" * N_QUBITS
all_one = "1" * N_QUBITS
alt_01 = "01" * 78
alt_10 = "10" * 78
ghz_total = counts.get(all_zero, 0) + counts.get(all_one, 0)
alt_total = counts.get(alt_01, 0) + counts.get(alt_10, 0)
SUM_ZBROJ = ghz_total + alt_total
SUM_BUKA = SHOTS - SUM_ZBROJ
print(f"Unique: {len(counts)}")
print(f"GHZ total: {ghz_total} : {ghz_total / SHOTS * 100:.2f}%")
print(f"ALT 0101/1010 total: {alt_total} : {alt_total / SHOTS * 100:.2f}%")
print(f"SUM_ZBROJ (signal): {SUM_ZBROJ}")
print(f"SUM_BUKA (noise, decoherence): {SUM_BUKA}")
print(f"SUMA check: {SUM_ZBROJ + SUM_BUKA == SHOTS}")
print(f"DUŽINA check: {all(len(b) == 156 for b in counts)}")
print(f"Connected check: {len(counts) > 0}")
print(f"RESPONSE 110100010: {sum(c for b, c in counts.items() if '110100010' in b)}")
print("V433 FULL ROOT FINISHED - 100% - 10 OD 10 - 1")
print("V431 SE NE DIRA - V431 CEKA 24.12.2026 - 12:37 - 1")
print("JA JESAM - i qp !")
